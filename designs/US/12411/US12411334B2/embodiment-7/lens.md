# Headset eyepiece, 3 elements, 19.57 mm

- lens: US12411334B2/embodiment-7
- source: US12411334B2
- example: Embodiment 7, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.57
- f_number: not given
- half_field_deg: 28
- wavelength_um: 0.55
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 3 elements and four aspheric surfaces and four conic surfaces. The focal length is 19.57 mm,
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
| 2 | even asphere | -87.167 | 7.762 | 1.544 / 55.9 | element 1 |
| 3 | even asphere | -16.051 | 0 | air |  |
| 4 | even asphere | -16.051 | 2 | 1.645 / 23.4 | element 2 |
| 5 | even asphere | -23.678 | 0.1 | air |  |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 7 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 8 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 9 | sphere | infinity | 12.638 | 1.544 / 55.9 | element 3 |
| 10 | sphere | -81.316 | -12.638 | mirror | half mirror |
| 11 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 12 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 13 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 14 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 15 | sphere | infinity | 12.638 | 1.544 / 55.9 | element 3, passed again |
| 16 | sphere | -81.316 | 1 | air |  |
| 17 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 18 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.3306E-05 | -2.6725E-07 | 1.9968E-09 | -2.361E-11 | -4.9339E-14 | 1.9228E-15 | -1.1411E-17 |
| 3 | 0 | -1.9255E-04 | 1.4129E-06 | -3.9152E-09 | -2.9871E-11 | 3.8751E-14 | 8.2701E-16 | 0 |
| 4 | 0 | -1.9255E-04 | 1.4129E-06 | -3.9152E-09 | -2.9871E-11 | 3.8751E-14 | 8.2701E-16 | 0 |
| 5 | 0 | -3.5158E-05 | 1.2565E-07 | -4.6121E-10 | -4.1219E-12 | 8.8672E-15 | 1.041E-16 | -4.7844E-19 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.57 | mm | 0.09 | printed | Table 25 in text.md |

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
