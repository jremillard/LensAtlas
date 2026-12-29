# Camera lens, 3 elements, 24.98 mm, f/4

- lens: US5677798A/embodiment-14-lens-table-15
- source: US5677798A
- example: Embodiment 14 lens table 15, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 24.98
- f_number: 4
- half_field_deg: 24
- magnification: -0.112
- wavelength_um: 0.567
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens system". It
has 3 elements and 3 aspheric surfaces. The focal length is 24.98 mm at f/4, with a half field of 24
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 252.384 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.563 | 3.93 | 1.60311 / 60.7 | element 1 |
| 2 | -25.879 | 2.25 | 1.68893 / 31.1 | element 2 |
| 3 | 9.317 | 0.9 | air | asphere |
| 4 | infinity | 2.15 | air | stop in the patent, stop |
| 5 | -26.03 | 4.5 | 1.49176 / 57.4 | 4 in the patent, element 3, asphere |
| 6 | -23.303 | 13.7373 | air | 5 in the patent, asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 2.6942 | -4.6457E-04 | 1.2285E-04 | -1.2893E-05 | 0 |
| 5 | 0 | -2.0256E-03 | 8.8731E-05 | -1.4103E-05 | 3.3033E-07 |
| 6 | 0 | -6.4211E-04 | -4.2292E-06 | 3.5026E-08 | -6.5725E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.98 | mm | 0.0999 | printed | lens table of Embodiment 14 lens table 15 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.75 | mm | 0.035 | printed | lens table of Embodiment 14 lens table 15 in text.md |
| ih | image height of the chief ray, magnitude | 24.0 deg | 12 | mm | 0.24 | printed | lens table of Embodiment 14 lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 10.941), `ih`
  (calculated 11.0885). The patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
