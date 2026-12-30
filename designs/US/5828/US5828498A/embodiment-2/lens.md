# Endoscope objective, 4 elements, 0.32 mm, f/2.9

- lens: US5828498A/embodiment-2
- source: US5828498A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.32
- f_number: 2.9
- half_field_deg: 50
- magnification: -0.039
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens of
endoscope". It has 4 elements and one aspheric surface. The focal length is 0.32 mm at f/2.9, with a
half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 7.73125 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.826 | 0.25 | 1.883 / 40.8 | element 1 |
| 2 | 11.562 | 0.07 | air |  |
| 3 | 72.072 | 0.25 | 1.88969 / 40.3 | element 2 |
| 4 | 1.341 | 0.06 | air |  |
| 5 | infinity | 0.03 | air | stop in the patent, stop |
| 6 | 0.792 | 0.6 | 1.883 / 40.8 | 5 in the patent, element 3 |
| 7 | -0.39 | 0.05 | 1.5201 / 50.8 | 6 in the patent, element 4 |
| 8 | -0.25 | 0.288807 | air | 7 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -2 | -1E+00 | 2.5E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.32 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.29 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.276407). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.039, like the distance of the
  image.
