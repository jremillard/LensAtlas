# Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres

- lens: US5050973A/embodiment-1
- source: US5050973A
- example: Embodiment 1, in text.md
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

- Object at a distance of 280.314 from surface 1.
- Stop: surface 5.
- F-number 7 (focal length divided by entrance pupil diameter).
- Half field: 26.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.597 | 6.19 | 1.65830 / 58.5 |  |
| 2 | 59.783 | 0.3 | air | asphere |
| 3 | 27.457 | 3.28 | 1.75520 / 27.5 |  |
| 4 | 21.098 | 9.09 | air |  |
| 5 | infinity | 9.09 | air | stop |
| 6 | -21.098 | 3.28 | 1.75520 / 27.5 |  |
| 7 | -27.457 | 0.3 | air |  |
| 8 | -59.783 | 6.19 | 1.65830 / 58.5 | asphere |
| 9 | -33.597 | 280.314 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.5955E-07 | -1.3018E-09 | 5.0661E-12 | -9.2296E-15 | 2.3541E-16 | -2.4566E-18 | 5.5916E-21 |
| 8 | 0 | 5.5955E-07 | 1.3018E-09 | -5.0661E-12 | 9.2296E-15 | -2.3541E-16 | 2.4566E-18 | -5.5916E-21 |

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
