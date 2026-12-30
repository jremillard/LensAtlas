# Reading lens, 2 elements, 4.066 mm

- lens: US5917661A/embodiment-3
- source: US5917661A
- example: Embodiment 3 in text.md
- type: reading lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.066
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Olympus for a reader of two-dimensional codes. Two plastic lenses with two aspheric
surfaces make the picture on a CCD; the stop stands behind the last lens. The focal length is 4.066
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
| 1 | 1442.39 | 7.4 | 1.48978 / 57.66 | element 1, asphere |
| 2 | -13.806 | 1.509 | air |  |
| 3 | -2.644 | 8.189 | 1.48978 / 57.66 | element 2, asphere |
| 4 | -2.174 | 0.047 | air |  |
| 5 | infinity | 6.903735 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.8442E-03 | 8.1027E-06 |
| 3 | 0 | -4.8917E-03 | 1.8965E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.066 | mm | 0.0163 | printed | Embodiment 3 in text.md |
| f1 | focal length of the first lens | d line | 27.967 | mm | 0.111868 | printed | the line above the table |
| f2 | focal length of the second lens | d line | 3.711 | mm | 0.014844 | printed | the line above the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives no F-number, no field and no object distance. Surface 5 is the aperture stop,
  behind the last lens.
- The indices are for the d line; the device uses red light of 610 to 700 nm, center 660 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
