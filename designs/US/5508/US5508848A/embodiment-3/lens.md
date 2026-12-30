# Camera lens, 2 elements, 17 mm, f/11

- lens: US5508848A/embodiment-3
- source: US5508848A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17
- f_number: 11
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Yamanashi Factory of Nissin Kohki, Mfg. Co., Ltd. from the patent "Wide-angle lens
for film-combined type cameras". It has 2 elements and 3 aspheric surfaces. The focal length is 17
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
| 1 | 22.27 | 1 | 1.61117 / 55.9 | element 1, asphere |
| 2 | 7.02 | 5 | air | asphere |
| 3 | 5.06 | 2.5 | 1.62299 / 58.1 | element 2, asphere |
| 4 | 17.07 | 1.5 | air |  |
| 5 | infinity | 17.92542 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.115 | -4.5E-05 | 3.01E-08 |
| 2 | -0.825 | 3.91E-05 | -2.98E-08 |
| 3 | -0.9086 | 2.51E-05 | -3E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.35 | printed | Embodiment 3 in text.md |
| first_lens | focal length of element 1 |  | -17.201 | mm | 0.03 | printed | Embodiment 3 in text.md |
| second_lens | focal length of element 2 |  | 10.69 | mm | 0.03 | printed | Embodiment 3 in text.md |
| element_1 | focal length of element 1 |  | -17.201 | mm | 0.0688 | printed | text.md |
| element_2 | focal length of element 2 |  | 10.69 | mm | 0.0428 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last printed space is taken as the distance to the diaphragm, which the text puts 1 to 3 mm
  behind the second lens.
- The patent prints no Abbe numbers. Those here are the usual values of the materials it names (SK8
  and SK15).
- The index of the first lens is printed as "1.6.1117"; 1.61117 is that of SK8.
- The table gives 17.32 mm; the patent prints 17 mm, a round number.
- The table was read by an AI from the text of the patent and traced before it was taken.
