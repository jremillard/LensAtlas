# Headset eyepiece, 3 elements, 19.82 mm

- lens: US12411334B2/embodiment-2
- source: US12411334B2
- example: Embodiment 2, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.82
- f_number: not given
- half_field_deg: 26.02
- wavelength_um: 0.55
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 3 elements and four aspheric surfaces and four conic surfaces. The focal length is 19.82 mm,
with a half field of 26.02 degrees. The light is reflected twice between a half mirror and a
reflective polarizer, so the eyepiece is short.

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
- Half field: 26.02 degrees.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | pupil of the eye, stop |
| 2 | even asphere | 24.606 | 6.704 | 1.544 / 55.9 | element 1 |
| 3 | even asphere | 126.414 | 4.096 | air |  |
| 4 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 5 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 7 | sphere | infinity | 2 | 1.645 / 23.4 | element 2 |
| 8 | sphere | 62.105 | 4.662 | 1.544 / 55.9 | element 3 |
| 9 | even asphere | -71.153 | -4.662 | mirror | half mirror |
| 10 | sphere | 62.105 | -2 | 1.645 / 23.4 | element 2, passed again |
| 11 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 12 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 13 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 14 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 15 | sphere | infinity | 2 | 1.645 / 23.4 | element 2, passed again |
| 16 | sphere | 62.105 | 4.662 | 1.544 / 55.9 | element 3, passed again |
| 17 | even asphere | -71.153 | 6.038 | air |  |
| 18 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 19 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -9.7435 | 6.4634E-05 | -6.9913E-07 | 4.9207E-09 | -1.8438E-11 | -1.5556E-13 | 5.1182E-16 | 1.8205E-18 | 5.3367E-20 | -4.1168E-22 |
| 3 | 90 | -3.0925E-05 | -3.6771E-07 | 1.9661E-09 | -9.7058E-12 | -6.4398E-14 | 6.8206E-17 | 2.2308E-18 | 5.4754E-21 | -7.8393E-23 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 5.0297E-06 | 1.2349E-08 | 1.5945E-10 | -1.0803E-12 | 2.0297E-15 | 2.9897E-17 | -1.3317E-19 | 0 | 0 |
| 17 | 0 | 5.0297E-06 | 1.2349E-08 | 1.5945E-10 | -1.0803E-12 | 2.0297E-15 | 2.9897E-17 | -1.3317E-19 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.82 | mm | 0.09 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The focal length is printed for light of 0.55 um. The table has the index for the d line only,
  which makes the focal length about 0.2 % longer.
- Surface 1 here is the row "0 Stop" of the patent, so all numbers are one higher than in the text.
- A distant object is imaged 0.5 mm behind the display, because the picture is seen at a distance of
  about 0.75 m. The patent does not print this distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
