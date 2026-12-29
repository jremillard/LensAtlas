# Camera lens, 3 elements, 25.07 mm, f/4

- lens: US5677798A/embodiment-12
- source: US5677798A
- example: Embodiment 12, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 25.07
- f_number: 4
- half_field_deg: not given
- magnification: -0.112
- wavelength_um: 0.567
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens system". It
has 3 elements and 3 aspheric surfaces. The focal length is 25.07 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 254.458 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.611 | 4.26 | 1.59021 / 61.2 | element 1 |
| 2 | 6.316 | 0.1 | 1.52425 / 50.8 | element 2 |
| 3 | 6.316 | 1.74 | air | asphere |
| 4 | infinity | 2.74 | air | stop in the patent, stop |
| 5 | -682.456 | 3.17 | 1.58761 / 29.9 | 4 in the patent, element 3, asphere |
| 6 | -155.411 | 14.4067 | air | 5 in the patent, asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 2.2519 | -7.0524E-04 | 1.3585E-04 | -1.6325E-05 | 0 |
| 5 | 0 | -1.717E-03 | 6.7683E-05 | -2.7572E-06 | -3.3622E-08 |
| 6 | 0 | -9.5818E-04 | 1.1319E-05 | -1.4413E-07 | -6.0723E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.07 | mm | 0.1 | printed | lens table of Embodiment 12 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.41 | mm | 0.0376 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 11.599). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
