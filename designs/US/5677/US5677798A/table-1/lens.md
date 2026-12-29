# Camera lens, 2 elements, 24.88 mm, f/4

- lens: US5677798A/table-1
- source: US5677798A
- example: Table 1, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, odd asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 24.88
- f_number: 4
- half_field_deg: not given
- magnification: -0.112
- wavelength_um: 0.567
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens system". It
has 2 elements and one aspheric surface. The focal length is 24.88 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 245.981 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5 | 5.39 | 1.77424 / 49.6 | element 1 |
| 2 | 8.25 | 2.1 | air |  |
| 3 | infinity | 1.76 | air | stop in the patent, stop |
| 4 | -8.736 | 4 | 1.49271 / 57.4 | 3 in the patent, element 2 |
| 5 | -8 | 15.5675 | air | 4 in the patent, asphere, to the image |

| surface | K | A1 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 5 | 0 | 2E+00 | -4.5972E-04 | -3.8027E-05 | 1.891E-06 | -8.9392E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.88 | mm | 0.0995 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 14.11 | mm | 0.0564 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 12.7807). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
