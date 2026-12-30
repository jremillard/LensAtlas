# Eyepiece for an electronic viewfinder, 4 elements, 17.69 mm

- lens: US12379584B2/example-2
- source: US12379584B2
- example: Example 2, in text.md
- type: viewfinder eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.69
- half_field_deg: 19.59
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for the electronic viewfinder of a camera, by Fujifilm. It has 4 lens elements and 6
aspheric surfaces. The lenses move together to set the sight of the user, and the pupil lies 15 mm
behind the last cover glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 15.
- Aperture: not given in the text. No expected value depends on it. Use 4 mm diameter at the stop
  for drawings.
- Field: object heights up to 6.34.
- No image: the light leaves at -1, -4.3 and +2.5 diopters.

| position | d4 | d12 |
|---|---|---|
| 1 | 2.2083 | 1.5763 |
| 2 | 1.132 | 2.6527 |
| 3 | 3.2847 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.5168 / 64.2 | cover glass |
| 2 | infinity | 4.3 | air |  |
| 3 | infinity | 0.5 | 1.49023 / 57.49 | cover glass |
| 4 | infinity | d4 | air |  |
| 5 | 91.9504 | 6.5 | 1.85108 / 40.12 | element 1, asphere |
| 6 | -12.1724 | 2.3846 | air | asphere |
| 7 | -9.5278 | 1.5 | 1.63351 / 23.63 | element 2, asphere |
| 8 | 35.3618 | 0.4068 | air | asphere |
| 9 | 82.7152 | 6.0553 | 1.53389 / 55.98 | element 3, asphere |
| 10 | -12.3152 | 0.4007 | air | asphere |
| 11 | -35.9528 | 2.0559 | 1.7725 / 49.6 | element 4 |
| 12 | -19.7552 | d12 | air |  |
| 13 | infinity | 0.8 | 1.49023 / 57.5 | cover glass |
| 14 | infinity | 15 | air | to the image |
| 15 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -1.588982E-04 | 3.2745187E-06 | -4.5964816E-08 | -1.9359753E-09 | 6.5481398E-11 | 4.413505E-13 | -3.7601848E-14 | 4.9174793E-16 | -2.0659462E-18 |
| 6 | 0 | 1.2128039E-04 | 8.2161262E-07 | -3.7385111E-08 | 5.9153245E-10 | 1.5646E-12 | -3.4729364E-14 | 2.2612048E-17 | -9.8053636E-18 | 9.9458273E-20 |
| 7 | 0 | 2.5922141E-04 | -3.2763053E-06 | 6.4545393E-08 | -3.5131575E-10 | -2.8102921E-12 | 5.1327458E-14 | 8.0623898E-17 | -1.2428993E-17 | 1.171024E-19 |
| 8 | 0 | -1.1410979E-04 | -1.6252739E-07 | 1.8393313E-09 | 1.9599303E-11 | 1.8371722E-14 | -3.7741434E-15 | 1.970502E-17 | 1.0328796E-19 | -1.0341988E-21 |
| 9 | 0 | -4.9178457E-05 | -3.571972E-07 | 1.5222985E-09 | 1.869377E-11 | -4.5007505E-14 | 3.6557257E-16 | 4.9044592E-18 | -2.1638071E-20 | -3.2863725E-22 |
| 10 | 0 | 5.0224682E-05 | -3.2340844E-07 | 7.1973686E-09 | -4.586183E-11 | -3.6016502E-14 | 2.3328402E-15 | -8.4468819E-18 | 1.8924209E-20 | 5.0272287E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.69 | mm | 0.02 | printed | table 6 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.1 | printed | table 6 in text.md |
| f_2 | focal length | position 2 | 17.69 | mm | 0.02 | printed | table 6 in text.md |
| f_3 | focal length | position 3 | 17.69 | mm | 0.02 | printed | table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the display, on surface 1.
- The patent prints the whole apparent field for each setting; at position 1 it is 39.18 degrees.
- KA of the patent is 1 plus the usual conic constant.
- **Diopters:** table 6 prints -5.5 and +3.5 for positions 2 and 3. The spaces give -4.3 and +2.5,
  so the headings seem to be copied from another example.
- The table was read by an AI from the text of the patent and traced before it was taken.
