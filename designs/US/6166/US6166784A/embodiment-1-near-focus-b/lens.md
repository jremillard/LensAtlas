# Endoscope lens with switchable liquid crystal lenses, focused at 8 mm

- lens: US6166784A/embodiment-1-near-focus-b
- source: US6166784A
- example: First embodiment, state 3 in text.md
- type: endoscope lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.464
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens for an endoscope. Two thin layers of liquid crystal, 0.02 mm thick or less,
change their index and so switch the focus from 18.3 to 8 mm without any moving part. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8 from surface 1.
- Stop: surface 5.
- Aperture: 1.2 mm diameter at the stop.
- Field: image heights up to 1.135.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.655 | 0.8 | 1.88 / 40.78 | element 1 |
| 2 | 2.206 | 2.85 | air |  |
| 3 | 7.352 | 0.7 | 1.85 / 23.78 | element 2 |
| 4 | 25.586 | 0.85 | air |  |
| 5 | infinity | 0.154 | air | stop |
| 6 | infinity | 0.48 | 1.88 / 40.78 | element 3 |
| 7 | 27.008 | 0.02 | 1.52 | element 4 |
| 8 | infinity | 0.3 | 1.88 / 40.78 | element 5 |
| 9 | infinity | 0.02 | 1.76 | element 6 |
| 10 | -27.008 | 0.48 | 1.88 / 40.78 | element 7 |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 2 | 1.59 / 61.18 | element 8 |
| 13 | -2.439 | 0.5 | 1.85 / 23.78 | element 9 |
| 14 | -4.515 | 0.1 | air |  |
| 15 | 6.855 | 1.42 | 1.73 / 54.68 | element 10 |
| 16 | -32.264 | 0.1 | air |  |
| 17 | 5.532 | 3.07 | 1.73 / 54.68 | element 11 |
| 18 | -4.295 | 0.6 | 1.85 / 23.78 | element 12 |
| 19 | 21.64 | 1.39 | air |  |
| 20 | infinity | 0.7 | 1.52 / 64.15 | element 13 |
| 21 | infinity | -0.002767266 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.464 | mm | 0.008 | printed | First embodiment, state 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the refractive indices with two decimals only. So the focal lengths follow
  within 0.5 % and the image lies up to 0.07 mm off the printed place.
- Lost minus sign: the radius of surface 18 is printed without one. Only with it do the focal
  lengths follow in all states, and the image stays in place when the focus is switched.
- A nematic liquid crystal has two indices, 1.52 for the ordinary and 1.76 for the extraordinary
  ray. An Abbe number is not given for it. Here: light swinging along the molecules of the second
  layer: its index is 1.76.
- The table was read by an AI from the text of the patent and traced before it was taken.
