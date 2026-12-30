# Headset eyepiece, 3 elements, 18.17 mm

- lens: US12411334B2/embodiment-5
- source: US12411334B2
- example: Embodiment 5, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.17
- f_number: not given
- half_field_deg: 28
- wavelength_um: 0.55
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 3 elements and six aspheric surfaces and three conic surfaces. The focal length is 18.17 mm,
with a half field of 28 degrees. The light is reflected twice between a half mirror and a reflective
polarizer, so the eyepiece is short.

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
- Half field: 28 degrees.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | pupil of the eye, stop |
| 2 | even asphere | 16.833 | 4.979 | 1.544 / 55.9 | element 1 |
| 3 | even asphere | 17.373 | 1.204 | air |  |
| 4 | even asphere | 24.044 | 4.664 | 1.544 / 55.9 | element 2 |
| 5 | even asphere | 102.772 | 2 | air |  |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 7 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 8 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 9 | sphere | infinity | 5.784 | 1.544 / 55.9 | element 3 |
| 10 | even asphere | -66.43 | -5.784 | mirror | half mirror |
| 11 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 12 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 13 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 14 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 15 | sphere | infinity | 5.784 | 1.544 / 55.9 | element 3, passed again |
| 16 | even asphere | -66.43 | 4.87 | air |  |
| 17 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 18 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.24483 | -1.3939E-05 | 2.3663E-09 | -3.1998E-10 | -1.0722E-12 | 5.0972E-15 | 4.5081E-18 | -8.9487E-20 |
| 3 | 0.03644 | -1.3675E-05 | -7.181E-08 | -3.7038E-10 | -1.2803E-12 | -2.4952E-15 | -8.4687E-18 | 1.2044E-20 |
| 4 | -0.053088 | -3.8894E-06 | -8.5553E-09 | -2.5552E-11 | 4.4043E-13 | -1.4351E-16 | -6.0146E-18 | 6.266E-20 |
| 5 | -63.63 | -8.0253E-06 | -2.6639E-08 | 4.126E-11 | 4.1232E-13 | 9.0535E-16 | 4.0754E-19 | -8.9767E-23 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1.2456 | 5.976E-06 | 1.2082E-08 | -1.1398E-11 | 8.5732E-13 | -4.6428E-16 | -4.7947E-17 | 2.7543E-19 |
| 16 | -1.2456 | 5.976E-06 | 1.2082E-08 | -1.1398E-11 | 8.5732E-13 | -4.6428E-16 | -4.7947E-17 | 2.7543E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.17 | mm | 0.09 | printed | Table 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The focal length is printed for light of 0.55 um. The table has the index for the d line only,
  which makes the focal length about 0.2 % longer.
- Surface 1 here is the row "0 Stop" of the patent, so all numbers are one higher than in the text.
- A distant object is imaged 0.4 mm behind the display, because the picture is seen at a distance of
  about 0.75 m. The patent does not print this distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
