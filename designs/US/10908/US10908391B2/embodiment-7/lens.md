# Infrared lens, 4 elements, 2.43 mm, f/1.12

- lens: US10908391B2/embodiment-7
- source: US10908391B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 2.43
- f_number: 1.12
- half_field_deg: 39
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.43 mm at f/1.12, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 800 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.782 | 0.618 | 1.634 / 20.4 | element 1, asphere |
| 2 | 3.724 | 0.104 | air | asphere |
| 3 | infinity | 0.324 | air | stop |
| 4 | 6.269 | 0.452 | 1.634 / 20.4 | element 2, asphere |
| 5 | 9.571 | 0.266 | air | asphere |
| 6 | -2.146 | 0.514 | 1.634 / 20.4 | element 3, asphere |
| 7 | -1.345 | 0.03 | air | asphere |
| 8 | 1.164 | 0.461 | 1.634 / 20.4 | element 4, asphere |
| 9 | 1.005 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.508 / 64.2 |  |
| 11 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.893 | 2.2871E-01 | -2.4028E-01 | 2.1108E-01 | -1.3519E-01 | 5.5456E-02 | -1.3529E-02 | 0 |
| 2 | -90 | 1.6683E-01 | -4.0477E-01 | 5.9157E-01 | -5.7646E-01 | 2.8573E-01 | -5.573E-02 | 0 |
| 4 | -22.139 | -7.3375E-02 | -1.5177E-01 | 9.2074E-02 | -1.5585E-01 | 1.3923E-01 | -4.7814E-02 | 0 |
| 5 | 3.3826 | 5.4816E-02 | -2.2642E-01 | 2.1095E-01 | -2.5098E-01 | 1.4176E-01 | -2.8793E-02 | 0 |
| 6 | -0.44915 | 4.0922E-01 | -8.3288E-01 | 1.2783E+00 | -1.2795E+00 | 6.4285E-01 | -1.2488E-01 | 0 |
| 7 | -7.7853 | -3.3273E-01 | 4.6037E-01 | -4.5714E-01 | 2.8179E-01 | -9.7385E-02 | 1.7012E-02 | 0 |
| 8 | -1.0411 | -3.8417E-01 | 3.0207E-01 | -2.6437E-01 | 1.6999E-01 | -6.6814E-02 | 1.4253E-02 | -1.2491E-03 |
| 9 | -1.0137 | -3.41E-01 | 1.8811E-01 | -8.7294E-02 | 2.709E-02 | -4.9494E-03 | 3.6576E-04 | 7.2374E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 27.2 | mm | 0.218 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.55 | mm | 0.0364 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 92.65 | mm | 0.741 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
