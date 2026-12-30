# Endoscope lens with switchable liquid crystal lenses, focused at 8 mm

- lens: US6166784A/embodiment-2-near-focus-b
- source: US6166784A
- example: Second embodiment, state 3 in text.md
- type: endoscope lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.57
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens for an endoscope. Two thin layers of liquid crystal, 0.02 mm thick or less,
change their index and so switch the focus from 15 to 8 mm without any moving part. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8 from surface 1.
- Stop: surface 5.
- Aperture: 0.54 mm diameter at the stop.
- Field: image heights up to 1.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | 1.88 / 40.78 | element 1 |
| 2 | 1.007 | 0.73 | air |  |
| 3 | 5.905 | 2.12 | 1.77 / 49.6 | element 2 |
| 4 | -1.999 | 0.1 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.37 | 1.52 / 64.15 | element 3 |
| 7 | infinity | 0.02 | 1.52 | element 4 |
| 8 | -27.008 | 0.3 | 1.52 / 64.15 | element 5 |
| 9 | 27.008 | 0.02 | 1.76 | element 6 |
| 10 | infinity | 0.37 | 1.52 / 64.15 | element 7 |
| 11 | infinity | 0.03 | air |  |
| 12 | infinity | 0.62 | 1.51 / 75 | element 8 |
| 13 | infinity | 0.16 | air |  |
| 14 | 5.781 | 1.3 | 1.7 / 55.53 | element 9 |
| 15 | -1.442 | 0.28 | 1.85 / 23.78 | element 10 |
| 16 | -5.018 | 0.1 | air |  |
| 17 | infinity | 0.4 | 1.52 / 59.89 | element 11 |
| 18 | infinity | 0.871 | air |  |
| 19 | infinity | 1 | 1.52 / 64.15 | element 12 |
| 20 | infinity | 1.25 | 1.53 / 59.89 | element 13 |
| 21 | infinity | 0.02198646 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.57 | mm | 0.008 | printed | Second embodiment, state 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the refractive indices with two decimals only. So the focal lengths follow
  within 0.5 % and the image lies up to 0.07 mm off the printed place.
- Lost minus signs: the radius of surface 4 is printed without one and the radius of surface 8 is
  printed without one. Only with it do the focal lengths follow in all states, and the image stays
  in place when the focus is switched.
- The aperture diameter is printed as 1.4 mm. With the printed F-number 7.39 it must be about 0.54
  mm, as in the third embodiment, which has the same lenses; 0.54 mm is used.
- A nematic liquid crystal has two indices, 1.52 for the ordinary and 1.76 for the extraordinary
  ray. An Abbe number is not given for it. Here: light swinging along the molecules of the second
  layer: its index is 1.76.
- The table was read by an AI from the text of the patent and traced before it was taken.
