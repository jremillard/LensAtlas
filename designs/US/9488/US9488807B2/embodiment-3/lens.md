# Infrared lens, 5 elements, 5.45 mm, f/1.35

- lens: US9488807B2/embodiment-3
- source: US9488807B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 1.35
- half_field_deg: 30
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.45 mm at f/1.35, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.07 | air | stop |
| 2 | 2.442 | 1.51 | 1.537 / 55.9 | element 1, asphere |
| 3 | 4.443 | 0.233 | air | asphere |
| 4 | 2.045 | 0.33 | 1.62 / 23.5 | element 2, asphere |
| 5 | 2.197 | 0.879 | air | asphere |
| 6 | -10.72 | 1.139 | 1.527 / 55.7 | element 3, asphere |
| 7 | -37.201 | 0.128 | air | asphere |
| 8 | 3.717 | 0.902 | 1.527 / 55.7 | element 4, asphere |
| 9 | -2.969 | 0.3 | air | asphere |
| 10 | -2.459 | 0.5 | 1.527 / 55.7 | element 5, asphere |
| 11 | 3.741 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.51 / 64.2 |  |
| 13 | infinity | 0.238 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.371 | 2.0309E-02 | -2.0469E-03 | 1.7347E-03 | -7.6959E-04 | 2.2949E-04 | -3.8029E-05 | 2.9263E-06 |
| 3 | 4.3398 | -5.0649E-02 | 2.1852E-02 | -1.3361E-02 | 7.3493E-03 | -2.9447E-03 | 6.6558E-04 | -6.4272E-05 |
| 4 | -3.641 | -1.2833E-02 | -2.1483E-02 | 1.5626E-02 | -9.1498E-03 | 4.3285E-03 | -1.1435E-03 | 1.2298E-04 |
| 5 | -7.7684 | 6.7234E-02 | -7.8791E-02 | 5.3846E-02 | -2.7053E-02 | 1.0232E-02 | -2.4092E-03 | 2.6812E-04 |
| 6 | 44.941 | -1.1898E-02 | -9.2735E-03 | 9.9434E-03 | -1.0754E-02 | 6.2428E-03 | -1.8999E-03 | 2.4168E-04 |
| 7 | 89.396 | -5.8788E-02 | -2.5701E-02 | 2.8007E-02 | -1.1687E-02 | 2.5544E-03 | -2.7857E-04 | 1.1983E-05 |
| 8 | 1.0537 | -2.9301E-02 | -1.4375E-02 | 1.2714E-03 | 1.7448E-03 | -6.1782E-04 | 3.4756E-05 | 4.7466E-06 |
| 9 | -0.37924 | 1.0721E-01 | -4.093E-02 | -6.6595E-03 | 8.1713E-03 | -2.2679E-03 | 2.7264E-04 | -1.2051E-05 |
| 10 | -9.1585 | -1.2796E-02 | -2.8249E-02 | 1.3599E-02 | -2.3151E-03 | 1.4788E-04 | 1.5781E-06 | -4.0095E-07 |
| 11 | -0.24833 | -5.2774E-02 | 7.3578E-03 | 6.7106E-04 | -4.399E-04 | 6.875E-05 | -5.0045E-06 | 1.4718E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8 | mm | 0.064 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 26.14 | mm | 0.209 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -28.99 | mm | 0.232 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.28 | mm | 0.0262 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.74 | mm | 0.0219 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
