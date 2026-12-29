# Camera lens, 2 elements, 25.07 mm, f/4

- lens: US5677798A/embodiment-11
- source: US5677798A
- example: Embodiment 11, in text.md
- type: camera lens
- elements: 2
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
has 2 elements and 3 aspheric surfaces. The focal length is 25.07 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 254.818 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.511 | 4.7 | 1.59021 / 61.2 | element 1 |
| 2 | 5.823 | 1.54 | air | asphere |
| 3 | infinity | 2.22 | air | stop in the patent, stop |
| 4 | -247.913 | 3.81 | 1.49271 / 57.4 | 3 in the patent, element 2, asphere |
| 5 | -70.093 | 14.0248 | air | 4 in the patent, asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.7617 | -4.6793E-04 | 1.3905E-04 | -1.4918E-05 | 0 |
| 4 | 0 | -1.6382E-03 | 1.0412E-04 | -5.9664E-06 | 1.0144E-07 |
| 5 | 0 | -8.2933E-04 | 1.0654E-05 | -2.4688E-07 | -8.4195E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.07 | mm | 0.1 | printed | lens table of Embodiment 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.03 | mm | 0.0361 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 11.2171). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
