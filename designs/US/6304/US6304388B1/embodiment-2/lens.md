# Zoom lens for a film scanner or printer, 17 elements, magnification 0.86 to 0.54

- lens: US6304388B1/embodiment-2
- source: US6304388B1
- example: Embodiment 2 in text.md
- type: reproduction zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 170.4 to 225.03
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 17 elements
with spherical surfaces only. The focal length is 170.4 to 225.03 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 31.04 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 7 (the effective one at the image, in all positions).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | d14 | d18 | d28 | d36 | d41 |
|---|---|---|---|---|---|---|
| 1 | 170.4 | 2 | 1.2 | 48.268 | 4.874 | 10.00252 |
| 2 | 202.19 | 6.083 | 32.615 | 15.13 | 2.514 | 10.00109 |
| 3 | 225.03 | 2 | 52.221 | 0.1 | 2.021 | 10.00047 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.5231 / 50.95 | plate |
| 2 | infinity | 46.78 | air |  |
| 3 | -49.574 | 4 | 1.61659 / 36.66 | element 1 |
| 4 | 853.898 | 10 | air |  |
| 5 | -657.67 | 8 | 1.618 / 63.39 | element 2 |
| 6 | -83.759 | 1 | air |  |
| 7 | 186 | 8 | 1.618 / 63.39 | element 3 |
| 8 | -186 | 0.6 | air |  |
| 9 | 70.475 | 7 | 1.618 / 63.39 | element 4 |
| 10 | 310.03 | 2.6 | air |  |
| 11 | 36.463 | 8 | 1.691 / 54.75 | element 5 |
| 12 | 77.721 | 4 | 1.66446 / 35.84 | element 6 |
| 13 | 26.289 | 45 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | -266.013 | 1 | 1.67339 / 29.25 | element 7 |
| 16 | 38.14 | 1.19 | air |  |
| 17 | 41.241 | 1.4 | 1.8335 / 21 | element 8 |
| 18 | 125.271 | d18 | air |  |
| 19 | -294.514 | 5.36 | 1.7545 / 51.57 | element 9 |
| 20 | -52.468 | 0.1 | air |  |
| 21 | -57.881 | 2 | 1.67339 / 29.25 | element 10 |
| 22 | -287.308 | 0.1 | air |  |
| 23 | 207.293 | 10.96 | 1.4931 / 83.58 | element 11 |
| 24 | -35.374 | 0.1 | air |  |
| 25 | -35.341 | 1 | 1.74 / 31.72 | element 12 |
| 26 | 105.541 | 0.1 | air |  |
| 27 | 101.649 | 9.38 | 1.75 / 25.14 | element 13 |
| 28 | -68.984 | d28 | air |  |
| 29 | 41.095 | 13.32 | 1.7425 / 52.47 | element 14 |
| 30 | 61.318 | 28.03 | air |  |
| 31 | -122.336 | 2 | 1.70055 / 27.58 | element 15 |
| 32 | 34.795 | 3.72 | air |  |
| 33 | 92.393 | 6.17 | 1.4931 / 83.58 | element 16 |
| 34 | -61.576 | 0.1 | air |  |
| 35 | 40.753 | 9.99 | 1.85 / 40.04 | element 17 |
| 36 | 94.229 | d36 | air |  |
| 37 | infinity | 20 | 1.744 / 44.93 | plate |
| 38 | infinity | 2.4 | 1.5231 / 50.95 | plate |
| 39 | infinity | 0.5 | air |  |
| 40 | infinity | 0.8 | 1.5168 / 64.2 | plate |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.86 |  | 0.005 | printed | Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.63 |  | 0.005 | printed | Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -0.54 |  | 0.005 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image stays 10.00 mm behind the last surface in all three positions, to 0.002 mm. This tests
  the whole table; one wrong digit would move it.
- The focal lengths are calculated; the patent prints only the magnifications.
- The first two surfaces are the glass plate that holds the film, and the last ones a filter and the
  window of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
