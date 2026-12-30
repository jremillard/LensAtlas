# Camera lens, 7 elements, 35.91 mm, f/2.06

- lens: US10983315B2/example-5
- source: US10983315B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 35.91
- f_number: 2.06
- half_field_deg: 31.07
- wavelength_um: 0.4358
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and imaging apparatus". It
has 7 elements and 4 aspheric surfaces. The focal length is 35.91 mm at f/2.06, with a half field of
31.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 6 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.07 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.662 | 5.02 | 2.001 / 29.1 | element 1 |
| 2 | 212.406 | 0.9 | 1.89286 / 20.4 | element 2 |
| 3 | 15.827 | 1.67 | air |  |
| 4 | 61.177 | 1.9 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 1125.069 | 0.67 | air | asphere |
| 6 | infinity | 8.33 | air | stop |
| 7 | -13.016 | 0.9 | 1.72825 / 28.5 | element 4 |
| 8 | -242.788 | 6.46 | 1.85135 / 40.1 | element 5 |
| 9 | -14.291 | 0.15 | air | asphere |
| 10 | 344.603 | 6.81 | 1.83481 / 42.7 | element 6 |
| 11 | -86.277 | 1 | air | asphere |
| 12 | -38.941 | 1.63 | 1.64769 / 33.8 | element 7 |
| 13 | -152.656 | 15.044217 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -7.6176E-05 | -5.2215E-08 | -4.1896E-09 | 4.7502E-13 |
| 5 | 0 | -7.5876E-05 | -5.2454E-08 | -4.2425E-09 | 5.0437E-12 |
| 9 | 0 | 8.3111E-05 | 1.129E-07 | -6.7559E-11 | 5.8465E-12 |
| 11 | 0 | -6.8949E-05 | 1.9512E-07 | -4.615E-10 | 4.9411E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.91 | mm | 0.144 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.05 | mm | 0.0602 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
