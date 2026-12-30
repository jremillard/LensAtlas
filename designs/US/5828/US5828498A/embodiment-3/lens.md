# Endoscope objective, 6 elements, 0.72 mm, f/2.9

- lens: US5828498A/embodiment-3
- source: US5828498A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.72
- f_number: 2.9
- half_field_deg: 45
- magnification: -0.066
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens of
endoscope". It has 6 elements and one aspheric surface. The focal length is 0.72 mm at f/2.9, with a
half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.97112 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.736 | 0.3 | 1.883 / 40.8 | element 1 |
| 2 | 1.231 | 0.2 | air |  |
| 3 | 1.126 | 0.3 | 1.72916 / 54.7 | element 2 |
| 4 | 0.356 | 0.3 | air |  |
| 5 | infinity | 0.03 | air | stop in the patent, stop |
| 6 | 5.881 | 0.5 | 1.755 / 52.3 | 5 in the patent, element 3 |
| 7 | -0.683 | 0.26 | air | 6 in the patent |
| 8 | 2.772 | 0.5 | 1.92286 / 21.3 | 7 in the patent, element 4 |
| 9 | 0.7 | 0.8 | 1.72916 / 54.7 | 8 in the patent, element 5 |
| 10 | -1.176 | 0.15 | 1.5201 / 50.8 | 9 in the patent, element 6 |
| 11 | -0.834 | 0.545177 | air | 10 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -0.2002 | 7.8395E-01 | 3.5616E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.72 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.54 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.497618). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.066, like the distance of the
  image.
