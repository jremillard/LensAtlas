# Compact infrared telescope lens with two mirrors and a relay, 203 mm

- lens: US4431917A/table-1
- source: US4431917A
- example: Table 1, in text.md
- type: infrared lens
- elements: 8
- surfaces: sphere, even asphere, conic, mirror
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 203.2
- wavelength_um: 10
- reading: AI

## Description

A short infrared lens by Texas Instruments for the range from 8 to 12 µm. Two mirrors behind a thin
window lens make a first image. Lenses of zinc sulfide and zinc selenide relay it to a cooled
detector. The relay forms an image of the front opening at the cold shield, so that the detector
sees no warm parts, and it balances the change with temperature.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 57.15 | 2.54 | 2.212 |  |
| 2 | sphere | 54.61 | 42.672 | air |  |
| 3 | conic | -96.774 | -39.624 | mirror | first mirror |
| 4 | even asphere | -33.81756 | 27.61234 | mirror | second mirror |
| 5 | sphere | -6.09854 | 1.6002 | 2.607 |  |
| 6 | sphere | -5.1562 | 0.54102 | air |  |
| 7 | sphere | 8.2296 | 1.27 | 2.212 |  |
| 8 | sphere | 4.56692 | 5.66166 | air |  |
| 9 | sphere | 33.7947 | 2.159 | 2.607 |  |
| 10 | sphere | -17.27454 | 6.99516 | air |  |
| 11 | sphere | infinity | 1.016 | 4.004 | window |
| 12 | sphere | infinity | 1.524 | air |  |
| 13 | sphere | infinity | 1.016 | 4.004 | window |
| 14 | sphere | infinity | 10.414 | air |  |
| 15 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 3 | -0.76482 | 0 | 0 | 0 |
| 4 | -4.05731 | 8.78183E-08 | -3.80453E-12 | -5.47686E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | distance from the last window to the detector |  | 10.414 | mm | 0.1 | printed | Table 1, last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives no unit. Inches are taken here because in mm the whole lens would be only 2.4 mm
  long, too small for the missile seekers and thermal viewers that the text names. All lengths were
  multiplied by 25.4.
- The focal length was calculated: 8.0015 inches. The table has the mirrors with the radius signs of
  the light that goes straight on, as here.
- The drum stands 0.1 mm in front of the paraxial focus along the scan line. That evens out the
  field curvature over the scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
