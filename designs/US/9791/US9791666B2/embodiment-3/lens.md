# Infrared lens, 4 elements, 4.99 mm, f/2.27

- lens: US9791666B2/embodiment-3
- source: US9791666B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.99
- f_number: 2.27
- half_field_deg: 14.2
- wavelength_um: 0.83
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.99 mm at f/2.27, with a half field of 14.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.83 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.38642 | 0.86 | 1.537 / 55.9 | element 1, asphere |
| 2 | -41.9942 | -0.022 | air | asphere |
| 3 | infinity | 0.112 | air | stop |
| 4 | 11.827 | 0.23 | 1.621 / 23.5 | element 2, asphere |
| 5 | 2.245 | 1.783 | air | asphere |
| 6 | -2.385 | 0.25 | 1.621 / 23.5 | element 3, asphere |
| 7 | -1.472 | 0.061 | air | asphere |
| 8 | -1.176 | 0.327 | 1.537 / 55.9 | element 4, asphere |
| 9 | -5.081 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.51 / 64.2 |  |
| 11 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.0411 | 1.7698E-01 | -1.388E-01 | 1.9652E-01 | -2.3023E-01 | 1.4863E-01 | -4.425E-02 |
| 2 | 45.301 | -3.8127E-02 | 3.0757E-01 | -6.6123E-01 | 5.8479E-01 | -2.4493E-01 | 3.6383E-02 |
| 4 | 6.3303 | 9.8169E-02 | 1.5353E-01 | 6.725E-02 | -1.0589E+00 | 1.4333E+00 | -5.7729E-01 |
| 5 | 1.3256 | 2.254E-01 | -5.6489E-01 | 3.5939E+00 | -9.5683E+00 | 1.2065E+01 | -5.6126E+00 |
| 6 | -5.1134 | -2.745E-01 | 4.0331E-01 | -1.4688E+00 | 9.5696E-01 | 9.8274E-01 | -8.3505E-01 |
| 7 | -3.6283 | 3.6858E-01 | -3.1931E-01 | -1.434E+00 | 2.3987E+00 | -1.0675E+00 | 7.7026E-02 |
| 8 | -0.91103 | 9.5903E-01 | -1.6811E+00 | 1.1657E+00 | 1.203E-01 | -4.1727E-01 | 1.1782E-01 |
| 9 | 14.423 | 1.6075E-01 | -6.455E-01 | 1.0136E+00 | -8.0991E-01 | 3.218E-01 | -4.5561E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.99 | mm | 0.02 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.51 | mm | 0.0361 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.61 | mm | 0.0449 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.94 | mm | 0.0235 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
