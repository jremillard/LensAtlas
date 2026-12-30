# Headset eyepiece, 5 elements, 25.42 to 24.04 mm

- lens: US12449660B2/embodiment-8
- source: US12449660B2
- example: Embodiment 8, in text.md
- type: headset eyepiece
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.42 to 24.04
- f_number: not given
- half_field_deg: 43.7 to 50.15
- wavelength_um: 0.555
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 5 elements and nine aspheric surfaces and four conic surfaces. The focal length is 25.42 to
24.04 mm, with a half field of 43.7 to 50.15 degrees. The light is reflected twice between a half
mirror and a reflective polarizer, so the eyepiece is short. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index and Abbe number are at the d line (587.6 nm), although the lens is made for the wavelength above.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 10 mm diameter at the stop.
- Half field: see the table.
- Image: surface 24, plane.

| position | d5 | d22 | focal length | half field (deg) |
|---|---|---|---|---|
| 1 | 5.845 | 0.57 | 25.42 | 43.7 |
| 2 | 0.5 | 5.915 | 24.04 | 50.15 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 84.681 | 4.112 | 1.545 / 57 | element 1 |
| 3 | even asphere | -40.94 | 0.46 | air |  |
| 4 | even asphere | -43.228 | 2.979 | 1.657 / 20.9 | element 2 |
| 5 | even asphere | -87.131 | d5 | air |  |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 7 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 8 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 9 | sphere | infinity | 1.8 | 1.657 / 20.9 | element 3 |
| 10 | sphere | -402.954 | 7.904 | 1.545 / 57 | element 4 |
| 11 | even asphere | -63.736 | 2 | 1.657 / 20.9 | element 5 |
| 12 | even asphere | -93.761 | -2 | mirror | half mirror |
| 13 | even asphere | -63.736 | -7.904 | 1.545 / 57 | element 4, passed again |
| 14 | sphere | -402.954 | -1.8 | 1.657 / 20.9 | element 3, passed again |
| 15 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 16 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 17 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 18 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 19 | sphere | infinity | 1.8 | 1.657 / 20.9 | element 3, passed again |
| 20 | sphere | -402.954 | 7.904 | 1.545 / 57 | element 4, passed again |
| 21 | even asphere | -63.736 | 2 | 1.657 / 20.9 | element 5, passed again |
| 22 | even asphere | -93.761 | d22 | air |  |
| 23 | sphere | infinity | 0.1 | 1.533 / 56 | phase |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.0082E-05 | 2.9631E-07 | -3.0455E-09 | 1.8852E-11 | -7.3407E-14 | 1.57E-16 | -1.3465E-19 |
| 3 | 1.3242 | -5.3827E-05 | 1.069E-06 | -7.6409E-09 | 2.3987E-11 | -2.7515E-14 | 0 | 0 |
| 4 | -0.099328 | -7.7335E-05 | 1.3451E-06 | -9.0194E-09 | 2.8909E-11 | -3.3947E-14 | -2.2088E-17 | 6.2136E-20 |
| 5 | 0 | -6.9716E-05 | 5.2013E-07 | -2.9477E-09 | 1.0134E-11 | -1.9021E-14 | 9.262E-18 | 1.8312E-20 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -13.307 | -2.4581E-05 | 3.9578E-08 | -4.3587E-11 | 1.5074E-14 | 0 | 0 | 0 |
| 12 | -21.991 | -9.8415E-07 | 1.8569E-10 | -4.948E-12 | 2.7655E-14 | -7.8498E-17 | 1.026E-19 | -5.1703E-23 |
| 13 | -13.307 | -2.4581E-05 | 3.9578E-08 | -4.3587E-11 | 1.5074E-14 | 0 | 0 | 0 |
| 21 | -13.307 | -2.4581E-05 | 3.9578E-08 | -4.3587E-11 | 1.5074E-14 | 0 | 0 | 0 |
| 22 | -21.991 | -9.8415E-07 | 1.8569E-10 | -4.948E-12 | 2.7655E-14 | -7.8498E-17 | 1.026E-19 | -5.1703E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.42 | mm | 0.09 | printed | Table 29 in text.md |
| f_2 | focal length | position 2 | 24.04 | mm | 0.09 | printed | Table 29 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The focal length is printed for light of 0.555 um. The table has the index for the d line only,
  which makes the focal length about 0.2 % longer.
- Surface 1 here is the row "0 Stop" of the patent, so all numbers are one higher than in the text.
- Position 1 is for a near point, position 2 for a far point. The patent does not print the two
  distances. From the table, the picture on the display is seen at about 0.1 m and at about 1 m, so
  a distant object is imaged behind the display. The field and the focal length are printed for
  both.
- The table was read by an AI from the text of the patent and traced before it was taken.
