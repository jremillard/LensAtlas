# Projection television lens fully corrected for color, 6 lenses, f = 89.4 mm

- lens: US4963007A/table-2
- source: US4963007A
- example: Table II, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.0
- wavelength_um: 0.5461
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d10 |
|---|---|---|---|
| 1 | 89.4 | 972.1 | 40.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.2416 | 17.5 | 1.49354 / 57.34 | asphere |
| 2 | 1890.729 | 6.3993 | air | asphere |
| 3 | -353.7105 | 6 | 1.59495 / 30.7 | asphere |
| 4 | 168.5545 | 7.975 | air | asphere |
| 5 | 76.7012 | 29.5 | 1.59142 / 61.03 |  |
| 6 | -102.6833 | 0.45 | air |  |
| 7 | -140.5109 | 6 | 1.59495 / 30.7 | asphere |
| 8 | 2405.577 | 1.8204 | air | asphere |
| 9 | 3614.154 | 13 | 1.49354 / 57.34 | asphere |
| 10 | -107.5106 | d10 | air | asphere |
| 11 | -54.2507 | 5 | 1.49354 / 57.34 | asphere |
| 12 | -52 | 5 | 1.433 / 50 |  |
| 13 | infinity | 13.1 | 1.566 / 50 |  |
| 14 | -350 | -0.0007 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.3258 | -3.0278E-07 | -3.9696E-10 | 6.5578E-13 | -5.4355E-16 | 2.2972E-19 | -4.5485E-23 |
| 2 | 0 | 5.0238E-07 | 2.9645E-10 | -1.9419E-13 | 1.5207E-16 | -1.4647E-19 | 3.5404E-23 |
| 3 | 0 | 3.3721E-07 | -1.1255E-10 | -6.7345E-14 | -2.3116E-17 | -5.7597E-21 | 5.9609E-24 |
| 4 | 0 | 4.5051E-07 | -3.9788E-12 | 1.5672E-13 | 4.4925E-17 | 3.6143E-20 | -1.1782E-23 |
| 7 | 0 | -1.7777E-07 | 1.4069E-09 | -7.7347E-13 | 2.9025E-16 | -6.9186E-20 | 3.5744E-24 |
| 8 | 0 | 1.3689E-06 | 1.3175E-09 | -5.0402E-13 | -1.9391E-16 | 3.5271E-19 | -5.3285E-23 |
| 9 | 0 | 1.6754E-06 | -3.9851E-10 | 2.8977E-13 | -2.952E-16 | 2.0386E-19 | 4.4467E-23 |
| 10 | 0 | 3.3475E-07 | -1.6086E-10 | 1.1848E-13 | -6.0788E-17 | -6.6995E-20 | 8.2357E-23 |
| 11 | 0 | 6.1205E-06 | 5.3626E-09 | -3.5544E-12 | 6.397E-16 | 2.982E-19 | -1.0191E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 89.4 | mm | 0.358 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- As for Table I, the conic constant 1.3258 is taken for surface 1.
- The distance d10 (Z1) is not in the text. With 40.2 mm the lens has the printed focal length 89.4
  mm, and the picture is sharp at the tube for a screen at about 0.9 m. So this value is used.
- The indices of the table are for green light (e line, 546 nm), the main color of the picture tube.
- The last printed thickness is almost zero: the picture lies on the inside of the glass plate of
  the tube. The distance of the screen is not printed. It is calculated so that the paraxial image
  lies on the plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
