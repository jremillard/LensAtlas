# Camera lens, 2 elements, 24.81 mm, f/5.6

- lens: US5677798A/embodiment-9
- source: US5677798A
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 24.81
- f_number: 5.6
- half_field_deg: 23
- magnification: -0.112
- wavelength_um: 0.567
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens system". It
has 2 elements and 2 aspheric surfaces. The focal length is 24.81 mm at f/5.6, with a half field of
23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 245.562 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.118 | 4.69 | 1.73065 / 54.7 | element 1 |
| 2 | 8.71 | 2.36 | air |  |
| 3 | infinity | 1.59 | air | stop in the patent, stop |
| 4 | -8.75 | 3.79 | 1.58761 / 29.9 | 3 in the patent, element 2, asphere |
| 5 | -9 | 16.275 | air | 4 in the patent, asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.68E-03 | -7.8E-05 | 3.35E-06 | -1.52E-06 |
| 5 | -0.65 | -5.35E-04 | -2.92E-05 | 1.22E-07 | -5.35E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.81 | mm | 0.0992 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.28 | mm | 0.0651 | printed | lens table of Embodiment 9 in text.md |
| ih | image height of the chief ray, magnitude | 23.0 deg | 12.1 | mm | 0.242 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 13.4968), `ih`
  (calculated 10.5083). The patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
