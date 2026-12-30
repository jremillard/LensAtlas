# Endoscope lens with switchable liquid crystal lenses, focused at 3.7 mm

- lens: US6166784A/embodiment-4-near-focus-b
- source: US6166784A
- example: Fourth embodiment, state 3 in text.md
- type: endoscope lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.5327
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens for an endoscope. Two thin layers of liquid crystal, 0.02 mm thick or less,
change their index and so switch the focus from 10 to 3.7 mm without any moving part. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3.7 from surface 1.
- Stop: surface 5.
- Aperture: 0.37 mm diameter at the stop.
- Field: image heights up to 1.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.46 | 1.88 / 40.78 | element 1 |
| 2 | 1.009 | 0.83 | air |  |
| 3 | 5.908 | 2.12 | 1.77 / 49.6 | element 2 |
| 4 | -2 | 0.1 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.3 | 1.56 / 60.67 | element 3 |
| 7 | infinity | 0.014 | 1.52 | element 4 |
| 8 | -16.304 | 0.25 | 1.56 / 60.67 | element 5 |
| 9 | 16.304 | 0.014 | 1.76 | element 6 |
| 10 | infinity | 0.3 | 1.56 / 60.67 | element 7 |
| 11 | infinity | 0.03 | air |  |
| 12 | infinity | 0.4 | 1.52 / 59.89 | element 8 |
| 13 | infinity | 0.03 | air |  |
| 14 | infinity | 0.62 | 1.51 / 75 | element 9 |
| 15 | infinity | 0.079 | air |  |
| 16 | 5.772 | 1.3 | 1.7 / 55.53 | element 10 |
| 17 | -1.273 | 0.28 | 1.85 / 23.78 | element 11 |
| 18 | -5.02 | 0.1 | air |  |
| 19 | infinity | 0.4 | 1.52 / 59.89 | element 12 |
| 20 | infinity | 0.89 | air |  |
| 21 | infinity | 1 | 1.52 / 64.15 | element 13 |
| 22 | infinity | 1.25 | 1.52 / 59.89 | element 14 |
| 23 | infinity | 0.1256006 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 0 | mm | 0.15 | printed | Fourth embodiment (d_23 = 0) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the refractive indices with two decimals only.
- The patent prints 1.597 mm for all three states. By the table it is 1.53 mm in the near states, so
  the focal length is not compared. The image lies 0.12 mm behind the printed place, about what
  two-decimal indices allow.
- A nematic liquid crystal has two indices, 1.52 for the ordinary and 1.76 for the extraordinary
  ray. An Abbe number is not given for it. Here: light swinging along the molecules of the second
  layer: its index is 1.76.
- The table was read by an AI from the text of the patent and traced before it was taken.
