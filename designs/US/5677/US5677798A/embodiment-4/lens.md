# Camera lens, 2 elements, 24.87 mm, f/4

- lens: US5677798A/embodiment-4
- source: US5677798A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 24.87
- f_number: 4
- half_field_deg: not given
- magnification: -0.112
- wavelength_um: 0.567
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens system". It
has 2 elements and 2 aspheric surfaces. The focal length is 24.87 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 246.918 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.64 | 5.4 | 1.77424 / 49.6 | element 1 |
| 2 | 9.8 | 2.14 | air |  |
| 3 | infinity | 1.68 | air | stop in the patent, stop |
| 4 | -10.59 | 6 | 1.52736 / 52.1 | 3 in the patent, element 2, asphere |
| 5 | -11.9 | 13.4814 | air | 4 in the patent, asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.6314E-03 | 1.5016E-05 | -1.0072E-05 | 4.695E-08 |
| 5 | 0 | -3.2588E-04 | -2.8234E-06 | -5.1896E-08 | -2.2355E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.87 | mm | 0.0995 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 12.02 | mm | 0.0481 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 10.696). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
