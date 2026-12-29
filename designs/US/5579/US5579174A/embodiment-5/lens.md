# Endoscope objective, 4 elements, 1.19 mm, f/8

- lens: US5579174A/embodiment-5
- source: US5579174A
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.19
- f_number: 8
- half_field_deg: 66
- magnification: -0.104
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens for
endoscope". It has 4 elements with spherical surfaces only. The focal length is 1.19 mm at f/8, with
a half field of 66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 11.9594 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.8 | element 1 |
| 2 | 0.953 | 0.11 | air |  |
| 3 | infinity | 0.05 | air | stop in the patent, stop |
| 4 | -4.46 | 0.51 | 1.72916 / 54.7 | 3 in the patent, element 2 |
| 5 | -0.503 | 0.11 | air | 4 in the patent |
| 6 | 3.226 | 0.3 | 1.80518 / 25.4 | 5 in the patent, element 3 |
| 7 | 0.752 | 0.7 | 1.58913 / 61.2 | 6 in the patent, element 4 |
| 8 | 2.017 | 0.28 | air | 7 in the patent |
| 9 | infinity | 0.6 | 1.53 / 50 | 8 in the patent |
| 10 | infinity | 0.4 | 1.54 / 40 | 9 in the patent |
| 11 | infinity | 0 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.19 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface with power |  | 2 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.15351). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.104, like the distance of the
  image.
