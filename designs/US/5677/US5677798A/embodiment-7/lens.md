# Camera lens, 3 elements, 24.85 mm, f/4.1

- lens: US5677798A/embodiment-7
- source: US5677798A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 24.85
- f_number: 4.1
- half_field_deg: not given
- magnification: -0.112
- wavelength_um: 0.567
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens system". It
has 3 elements and 2 aspheric surfaces. The focal length is 24.85 mm at f/4.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 245.887 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.59 | 3.63 | 1.80811 / 46.6 | element 1 |
| 2 | -102.101 | 1.2 | 1.79191 / 25.7 | element 2 |
| 3 | 9.469 | 2.32 | air |  |
| 4 | infinity | 1.91 | air | stop in the patent, stop |
| 5 | -9.65 | 6 | 1.49379 / 57.4 | 4 in the patent, element 3, asphere |
| 6 | -10.803 | 13.5923 | air | 5 in the patent, asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.6731E-03 | 1.9844E-05 | -1.1235E-05 | -1.915E-08 |
| 6 | 0 | -2.3351E-04 | -1.1809E-05 | 3.0162E-07 | -7.8834E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.85 | mm | 0.0994 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 12.14 | mm | 0.0486 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 10.8096). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
