# Camera lens, 3 elements, 24.98 mm, f/4

- lens: US5677798A/embodiment-14
- source: US5677798A
- example: Embodiment 14, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 24.98
- f_number: 4
- half_field_deg: not given
- magnification: -0.112
- wavelength_um: 0.567
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens system". It
has 3 elements and 3 aspheric surfaces. The focal length is 24.98 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 250.526 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.727 | 3.62 | 1.6516 / 58.5 | element 1 |
| 2 | -38.671 | 2.12 | 1.68893 / 31.1 | element 2 |
| 3 | 8.439 | 0.87 | air | asphere |
| 4 | infinity | 2.2 | air | stop in the patent, stop |
| 5 | -14.196 | 4.5 | 1.49176 / 57.4 | 4 in the patent, element 3, asphere |
| 6 | -13.536 | 14.5335 | air | 5 in the patent, asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 2.7111 | -6.0131E-04 | 7.1143E-05 | -9.1216E-06 | 0 |
| 5 | 0 | -2.1766E-03 | 1.2394E-04 | -2.8308E-05 | 7.9603E-07 |
| 6 | 0 | -6.1898E-04 | -5.947E-06 | 6.1977E-08 | -1.3935E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.98 | mm | 0.0999 | printed | lens table of Embodiment 14 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.55 | mm | 0.0382 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 11.7363). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
