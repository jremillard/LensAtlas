# Camera lens, 2 elements, 24.85 mm, f/4

- lens: US5677798A/embodiment-3
- source: US5677798A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 24.85
- f_number: 4
- half_field_deg: not given
- magnification: -0.112
- wavelength_um: 0.567
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens system". It
has 2 elements and 2 aspheric surfaces. The focal length is 24.85 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 245.71 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7 | 5.48 | 1.77424 / 49.6 | element 1 |
| 2 | 9.93 | 2.31 | air |  |
| 3 | infinity | 1.69 | air | stop in the patent, stop |
| 4 | -9.566 | 6 | 1.52736 / 52.1 | 3 in the patent, element 2, asphere |
| 5 | -10.66 | 13.3992 | air | 4 in the patent, asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.6336E-03 | 2.7433E-06 | -8.8188E-06 | -8.7781E-08 |
| 5 | 0 | -2.7818E-04 | -7.2086E-06 | 1.1812E-07 | -5.4586E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.85 | mm | 0.0994 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 11.94 | mm | 0.0478 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 10.6159). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
