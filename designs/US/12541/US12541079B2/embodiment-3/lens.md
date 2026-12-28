# Infrared lens, 3 elements, 1.11 mm, f/1.45

- lens: US12541079B2/embodiment-3
- source: US12541079B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.11
- f_number: 1.45
- half_field_deg: 29.9
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 1.11 mm at f/1.45, with a half field of 29.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.072 | air | stop |
| 2 | 0.844 | 0.347 | 1.73 / 35 | element 1, asphere |
| 3 | -9.2959 | 0.001 | air | asphere |
| 4 | infinity | 0.285 | air |  |
| 5 | -0.3006 | 0.175 | 1.731 / 27.5 | element 2, asphere |
| 6 | -0.3006 | 0.03 | air | asphere |
| 7 | -12.8775 | 0.404 | 1.731 / 27.5 | element 3, asphere |
| 8 | 2.3203 | 0.09 | air | asphere |
| 9 | infinity | 0.15 | 1.508 / 64.2 |  |
| 10 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.03321 | -1.4392069E-01 | 6.2617572E+00 | -1.5870876E+02 | 1.4347317E+03 | -6.7700639E+03 | 1.1614282E+04 | 0 |
| 3 | 88.4558 | -9.0227566E-01 | -1.2207659E+01 | 2.4675306E+02 | -3.5460662E+03 | 2.8500729E+04 | -1.1868191E+05 | 1.9966363E+05 |
| 5 | -1.13341 | 2.0121702E+00 | 7.5644345E+01 | -1.8614517E+03 | 3.3824066E+04 | -4.0546961E+05 | 3.0656312E+06 | -1.4119786E+07 |
| 6 | -6.7939 | -5.642106E+00 | 1.0391739E+02 | -1.2284406E+03 | 1.8136281E+04 | -2.166361E+05 | 1.7466114E+06 | -8.7410068E+06 |
| 7 | 31.0734 | 1.8633041E+01 | -6.6698217E+02 | 1.7580183E+04 | -3.3870532E+05 | 4.7330303E+06 | -4.8150367E+07 | 3.5837464E+08 |
| 8 | 1.3557 | -1.9249635E+00 | 1.8697957E+01 | -2.5493667E+02 | 2.8080557E+03 | -2.352078E+04 | 1.4136009E+05 | -5.9306241E+05 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 3.6143596E+07 | -3.9168557E+07 | 0 | 0 | 0 | 0 | 0 |
| 6 | 2.4443506E+07 | -2.9108666E+07 | 0 | 0 | 0 | 0 | 0 |
| 7 | -1.9542204E+09 | 7.7694464E+09 | -2.2204465E+10 | 4.4336418E+10 | -5.861865E+10 | 4.6052705E+10 | -1.6260163E+10 |
| 8 | 1.7046691E+06 | -3.273468E+06 | 4.0032306E+06 | -2.81465E+06 | 8.6495814E+05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.08 | mm | 0.00864 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.67 | mm | 0.0134 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.66 | mm | 0.0213 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
