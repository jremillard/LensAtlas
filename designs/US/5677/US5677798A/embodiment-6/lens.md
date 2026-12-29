# Camera lens, 3 elements, 24.85 mm, f/4.1

- lens: US5677798A/embodiment-6
- source: US5677798A
- example: Embodiment 6, in text.md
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

- Object at a distance of 245.88 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.71 | 3.46 | 1.83945 / 42.7 | element 1 |
| 2 | 717.04 | 1.2 | 1.81675 / 22.6 | element 2 |
| 3 | 9.523 | 2.48 | air |  |
| 4 | infinity | 1.95 | air | stop in the patent, stop |
| 5 | -9.812 | 6 | 1.49379 / 57.4 | 4 in the patent, element 3, asphere |
| 6 | -10.999 | 13.5168 | air | 5 in the patent, asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.6035E-03 | 1.2879E-05 | -9.3406E-06 | -5.3023E-08 |
| 6 | 0 | -2.351E-04 | -1.0969E-05 | 2.685E-07 | -7.0363E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.85 | mm | 0.0994 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 12.06 | mm | 0.0482 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 10.7346). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
