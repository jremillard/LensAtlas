# Copying zoom lens, 16 elements, 32.214 to 93.791 mm

- lens: US4449791A/embodiment-3
- source: US4449791A
- example: Third Embodiment in text.md
- type: copying zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 32.214 to 93.791
- magnification: -0.086 to -0.308
- wavelength_um: 0.5876
- reading: AI

## Description

A copying zoom lens by Nippon Kogaku K.K. from the patent "Three-group zoom lens". It has 16
elements with spherical surfaces only. The focal length is 32.214 to 93.791 mm. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 17. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | d7 | d17 | d29 |
|---|---|---|---|---|---|---|
| 1 | 32.214 | -0.086 | 341.18042 | 1.548 | 37.525 | 47.61974 |
| 2 | 44.205 | -0.118 | 334.13417 | 12.233 | 26.84 | 53.25672 |
| 3 | 65.207 | -0.181 | 324.48109 | 24.216 | 14.856 | 63.52546 |
| 4 | 93.791 | -0.308 | 304.7891 | 35.201 | 3.872 | 82.31958 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.806 | 2 | 1.71736 / 29.5 | element 1 |
| 2 | 56.247 | 11 | 1.67025 / 57.6 | element 2 |
| 3 | -208.885 | 1 | air |  |
| 4 | -149.871 | 2 | 1.54814 / 45.9 | element 3 |
| 5 | 434.555 | 0.1 | air |  |
| 6 | 48.661 | 4 | 1.717 / 48.1 | element 4 |
| 7 | 82.614 | d7 | air |  |
| 8 | 27.655 | 0.9 | 1.55115 / 49.6 | element 5 |
| 9 | 14.51 | 3.7 | air |  |
| 10 | 62.59 | 0.9 | 1.55115 / 49.6 | element 6 |
| 11 | 22.908 | 3.2 | air |  |
| 12 | -51.007 | 2 | 1.71736 / 29.5 | element 7 |
| 13 | -26.403 | 1.4 | air |  |
| 14 | -24.72 | 0.9 | 1.6223 / 53.1 | element 8 |
| 15 | 296.098 | 0.1 | air |  |
| 16 | 26.79 | 2 | 1.71736 / 29.5 | element 9 |
| 17 | 61.177 | d17 | air |  |
| 18 | 40.653 | 3 | 1.62041 / 60.4 | element 10 |
| 19 | -34.546 | 0.9 | 1.80518 / 25.4 | element 11 |
| 20 | -64.772 | 0.1 | air |  |
| 21 | 17.153 | 1.7 | 1.60311 / 60.7 | element 12 |
| 22 | 38.274 | 4.2 | air |  |
| 23 | -172.19 | 1.9 | 1.78797 / 47.5 | element 13 |
| 24 | 18.932 | 2.2 | air |  |
| 25 | -68.879 | 0.9 | 1.61266 / 44.5 | element 14 |
| 26 | 30.859 | 3.1 | 1.51823 / 59 | element 15 |
| 27 | -21.455 | 0.1 | air |  |
| 28 | 30.206 | 2.1 | 1.5186 / 70.1 | element 16 |
| 29 | 180.423 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of group 1, surfaces 1 to 7 |  | 109.85 | mm | 0.35 | printed | Third Embodiment in text.md |
| fg2 | focal length of group 2, surfaces 8 to 17 |  | -31.25 | mm | 0.15 | printed | Third Embodiment in text.md |
| fg3 | focal length of group 3, surfaces 18 to 29 |  | 36.48 | mm | 0.35 | printed | Third Embodiment in text.md |
| image_1 | image distance from the last surface | position 1 | 47.654 | mm | 0.15 | printed | Third Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 53.259 | mm | 0.15 | printed | Third Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 63.52 | mm | 0.15 | printed | Third Embodiment in text.md |
| image_4 | image distance from the last surface | position 4 | 82.256 | mm | 0.15 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens copies at a changing magnification. The patent prints the magnification and the image
  distance; the object distance is calculated from the magnification.
- The printed aperture ratio 1:5.9 to 1:21 is the effective one on the image side.
- The radius of surface 3 is printed as 208.885. Used here: -208.885. With the minus sign the focal
  length of the first group is 109.85 as printed and the image distances come out as printed at all
  four positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
