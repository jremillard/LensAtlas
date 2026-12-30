# Reading lens, 2 elements, 9.862 mm

- lens: US5917661A/embodiment-6
- source: US5917661A
- example: Embodiment 6 in text.md
- type: reading lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.862
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Olympus for a reader of two-dimensional codes. Two plastic lenses with two aspheric
surfaces make the picture on a CCD; the stop stands behind the last lens. The focal length is 9.862
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.614 | 5.675 | 1.48978 / 57.66 | element 1, asphere |
| 2 | -670.023 | 4.226 | air |  |
| 3 | -2.322 | 5.029 | 1.48978 / 57.66 | element 2, asphere |
| 4 | -1.918 | 0.063 | air |  |
| 5 | infinity | 4.253703 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.477E-04 | 7.4564E-07 |
| 3 | 0 | -4.3742E-03 | 2.7251E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.862 | mm | 0.0394 | printed | Embodiment 6 in text.md |
| f1 | focal length of the first lens | d line | 13.409 | mm | 0.053636 | printed | the line above the table |
| f2 | focal length of the second lens | d line | 4.421 | mm | 0.017684 | printed | the line above the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives no F-number, no field and no object distance. Surface 5 is the aperture stop,
  behind the last lens.
- The indices are for the d line; the device uses red light of 610 to 700 nm, center 660 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
