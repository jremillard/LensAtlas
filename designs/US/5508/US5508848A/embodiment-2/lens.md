# Camera lens, 2 elements, 18 mm, f/11

- lens: US5508848A/embodiment-2
- source: US5508848A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18
- f_number: 11
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Yamanashi Factory of Nissin Kohki, Mfg. Co., Ltd. from the patent "Wide-angle lens
for film-combined type cameras". It has 2 elements and 2 aspheric surfaces. The focal length is 18
mm at f/11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The conical constants are read as 1 + K and are reduced by 1 here. The formula is missing in the
  text; the light of embodiment 3 is sharp only this way.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16 | 1 | 1.5168 / 64.2 | element 1, asphere |
| 2 | 6 | 5 | air | asphere |
| 3 | 4.5 | 2.8 | 1.5168 / 64.2 | element 2 |
| 4 | 16 | 1.3 | air |  |
| 5 | infinity | 17.97153 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.53 | 6.21E-05 | -2.6E-06 | -1.98E-08 | 3.58E-10 |
| 2 | -0.9034 | 1.52E-03 | -1.35E-04 | 5.42E-06 | -1.03E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | Embodiment 2 in text.md |
| r2_ratio | radius 2 divided by (n - 1) and the focal length of element 1 |  | -0.604 |  | 0.002 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last printed space is taken as the distance to the diaphragm, which the text puts 1 to 3 mm
  behind the second lens.
- The patent prints no Abbe numbers. Those here are the usual values of the materials it names
  (BK7).
- The printed focal lengths of the two lenses (-20.178 and 11.780 mm) belong to an index of 1.492
  (acryl), not to the BK7 of the table; the printed ratio r2/((n-1)f1) follows from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
