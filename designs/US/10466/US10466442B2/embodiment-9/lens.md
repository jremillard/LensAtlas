# Infrared lens, 4 elements, 3.29 mm, f/2.27

- lens: US10466442B2/embodiment-9
- source: US10466442B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.29
- f_number: 2.27
- half_field_deg: 10.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection device,
detecting module and electronic device". It has 4 elements and 6 aspheric surfaces. The focal length
is 3.29 mm at f/2.27, with a half field of 10.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 732 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.018 | air | stop |
| 2 | infinity | 0.317 | 1.451 / 67.8 |  |
| 3 | infinity | 0.018 | air |  |
| 4 | infinity | 0.403 | 1.508 / 64.2 |  |
| 5 | infinity | 0.098 | air |  |
| 6 | 1.964 | 0.756 | 1.966 / 25.5 | element 1 |
| 7 | 4.912 | 0.037 | air |  |
| 8 | 0.793 | 0.382 | 1.634 / 20.4 | element 2, asphere |
| 9 | 0.608 | 0.744 | air | asphere |
| 10 | -1.13 | 0.244 | 1.634 / 20.4 | element 3, asphere |
| 11 | -1.487 | 0.276 | air | asphere |
| 12 | -1.465 | 0.611 | 1.535 / 56 | element 4, asphere |
| 13 | -0.826 | 0.244 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -0.5654 | 9.7911E-02 | 4.6181E-02 | 2.2083E-01 | -2.7401E-01 | 7.799E-02 |
| 9 | -1.1175 | 4.858E-01 | -7.3103E-02 | 1.9935E+00 | -7.2919E+00 | -4.1882E+00 |
| 10 | -0.13184 | 2.4863E-01 | -2.2242E+00 | 2.0679E+01 | -1.1574E+02 | 9.6932E+01 |
| 11 | -30.284 | -6.4304E-02 | 5.2059E+00 | -7.9275E+00 | 1.8318E+01 | -5.3225E+01 |
| 12 | 1.8945 | 6.3669E-01 | -8.751E-01 | 8.2904E+00 | -1.6693E+01 | 1.0725E+01 |
| 13 | -0.059682 | 1.1271E-01 | -4.37E-01 | 1.9741E+00 | -3.4329E+00 | 4.027E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.29 | mm | 0.0132 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.41 | mm | 0.163 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.14 | mm | 0.0811 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element2` (calculated -20.6752): weak meniscus; its focal length is very
  sensitive to the rounding of the data (calculated -20.68, printed -20.41).
