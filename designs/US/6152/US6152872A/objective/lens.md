# Arthroscope objective of plastic lenses with a tilting prism

- lens: US6152872A/objective
- source: US6152872A
- example: Table 1 in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.1974
- wavelength_um: 0.5876
- reading: AI

## Description

The front lens of a throw-away endoscope for joints (arthroscope), all of plastic. A prism behind
the first small lens turns the view to the side; it is drawn straight here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 5.7 from surface 1.
- Stop: not given. Use surface 7. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.59 / 30.9 | element 1 |
| 2 | 0.8 | 0.7 | air |  |
| 3 | -1.1 | 1 | 1.59 / 30.9 | element 2 |
| 4 | infinity | 1.4 | 1.59 / 30.9 | element 3 |
| 5 | infinity | 1.4 | 1.59 / 30.9 | element 4 |
| 6 | infinity | 0.2 | air |  |
| 7 | 19.763 | 1 | 1.59 / 30.9 | element 5 |
| 8 | 1.5 | 1.9 | 1.492 / 57.4 | element 6 |
| 9 | -2.062 | 0.3 | air |  |
| 10 | 4.132 | 2.5 | 1.492 / 57.4 | element 7 |
| 11 | -1.5 | 1 | 1.59 / 30.9 | element 8 |
| 12 | 4 | 1.4 | 1.492 / 57.4 | element 9 |
| 13 | 2.304 | 0.6 | air |  |
| 14 | 2.391 | 2 | 1.492 / 57.4 | element 10 |
| 15 | -4.3 | 1.5 | 1.59 / 30.9 | element 11 |
| 16 | -11.5 | 4.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 4.8 | mm | 0.1 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is a variable in the table and is not printed. With 5.7 mm the picture lies
  4.8 mm behind the last lens, as printed; with a far object it lies 4.6 mm behind it.
- Surfaces 4 and 5 are the two mirror faces of the prism.
- The text says that an aperture stop may stand between the prism and the first doublet. Its place
  is not given.
- The table was read by an AI from the text of the patent and traced before it was taken.
