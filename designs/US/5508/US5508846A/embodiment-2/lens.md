# Night vision objective, 60 degrees, F/1.35

- lens: US5508846A/embodiment-2
- source: US5508846A
- example: Embodiment 2
- type: infrared lens
- elements: 9
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.65
- f_number: 1.3531
- half_field_deg: 30
- wavelength_um: 0.72127
- reading: AI

## Description

A fast objective for night vision goggles with a wide field of 60 degrees. It works in the deep red
and near infrared and forms its image behind the glass window of the image intensifier tube. Four of
its surfaces are conic sections, which are easier to make than general aspheres. From the US Army.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 721.27 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 16.0.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.8581 | 5.5 | 1.687598 | SF15 |
| 2 | -25.83764 | 0.1 | air | asphere |
| 3 | 16.9671 | 2.0166 | 1.725042 | BaSF54 |
| 4 | 19.29467 | 3.0697 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 1241.4592 | 1.4 | 1.727984 | SF54 |
| 7 | 16.1366 | 6.1723 | 1.778378 | YGH52 (Ohara) |
| 8 | -34.7865 | 0.1 | air |  |
| 9 | 36.8618 | 7.6698 | 1.712596 | LaK10 |
| 10 | -21.258 | 0.1 | air |  |
| 11 | -36.045 | 1.4348 | 1.727240 | SF3 |
| 12 | 24.699 | 0.9369 | air |  |
| 13 | 52.1087 | 6.8612 | 1.712596 | LaK10 |
| 14 | -35.86489 | 2.8223 | air | asphere |
| 15 | -10.5141 | 1.4 | 1.662426 | SF5, asphere |
| 16 | -158.2766 | 1 | air |  |
| 17 | infinity | 4.5 | 1.483772 | FK5, window of the image tube |

Materials are the index alone. The glass names are in the remarks.

| surface | K |
|---|---|
| 2 | -1.62675 |
| 4 | 2.062159 |
| 14 | 6.855833 |
| 15 | -0.474816 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.65 | mm | 0.0866 | printed | table of the first-order data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed for 721.27 nm, the reference wavelength, and for six other wavelengths,
  see [text.md](../text.md).
- The pupil is printed 7.1155 mm behind the first surface.
- The image is on the inner side of the window of the image tube.
- Table 8 prints the curvature of A(2) as -0.05182779. The minus is wrong: with it the focal length
  would be 6.7 mm, with a plus it is 21.650 mm as printed, and the image falls on the inner side of
  the window.
- Table 8 prints K = -6.855833 for A(3). This minus is wrong as well: without it the path difference
  on the axis falls from 1.8 to 0.3 waves and the blur at 20 degrees from 0.25 to 0.02 mm. No other
  change of a sign does this.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the radius of surface 6 is 1241.4592; LensAtlas had 1241.459 before,
  because a digit was lost in reading. Text of the patent.
