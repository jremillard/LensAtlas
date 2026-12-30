# Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres

- lens: US5050973A/embodiment-2
- source: US5050973A
- example: Embodiment 2, in text.md
- type: copying lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 150
- f_number: 7
- half_field_deg: 26.5
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a copying machine, by Minolta. Four lenses stand symmetrically about the stop. The inner
surface of each outer lens is aspheric, which makes the lens shorter than older ones of the same
kind. From the patent "Symmetrical lens system for use in copying machine".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 282.189 from surface 1.
- Stop: surface 5.
- F-number 7 (focal length divided by entrance pupil diameter).
- Half field: 26.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.212 | 5.8 | 1.65830 / 58.5 |  |
| 2 | 59.295 | 0.3 | air | asphere |
| 3 | 26.175 | 3.24 | 1.76182 / 26.6 |  |
| 4 | 20.603 | 8.31 | air |  |
| 5 | infinity | 8.31 | air | stop |
| 6 | -20.603 | 3.24 | 1.76182 / 26.6 |  |
| 7 | -26.175 | 0.3 | air |  |
| 8 | -59.295 | 5.8 | 1.65830 / 58.5 | asphere |
| 9 | -34.212 | 282.189 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.5157E-07 | -8.2159E-10 | 4.7522E-12 | -5.9646E-14 | 3.7999E-16 | -2.1847E-18 | 4.7651E-21 |
| 8 | 0 | 7.5157E-07 | 8.2159E-10 | -4.7522E-12 | 5.9646E-14 | -3.7999E-16 | 2.1847E-18 | -4.7651E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 150 | mm | 0.6 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. They are calculated for a magnification of -1, at
  which the patent shows the curves.
- The aspheric coefficients of the two halves have opposite signs, as they must.
- The table was read by an AI from the text of the patent and traced before it was taken.
