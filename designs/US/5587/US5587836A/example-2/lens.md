# Relay lens for a head-mounted display, 1.18 and 0.82 times

- lens: US5587836A/example-2
- source: US5587836A
- example: Example 2 in text.md
- type: relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- magnification: 0.82 to 1.18
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens for a display worn on the head, by Olympus. It makes an image of the small display on a
plate of glass fibers, which the eyepiece then shows to the eye. Three elements in the middle slide
along to change the magnification between 1.18 and 0.82, and with it the angle of view.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 25.72 from surface 1.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/10 at the image for
  drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | magnification | d2 | d8 |
|---|---|---|---|
| 1 | 1.177 | 23.346 | 26.329 |
| 2 | 0.818 | 49.575 | 0.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -343.355 | 6 | 1.6968 / 56.5 |  |
| 2 | -43.237 | d2 | air |  |
| 3 | 28.365 | 10 | 1.6968 / 56.5 |  |
| 4 | -115.021 | 8.429 | air |  |
| 5 | -29.549 | 5 | 1.5487 / 45.6 |  |
| 6 | 13.535 | 13.18 | air |  |
| 7 | 200 | 18.145 | 1.6968 / 56.5 |  |
| 8 | -27.43 | d8 | air |  |
| 9 | 176.339 | 3 | 1.6398 / 34.5 |  |
| 10 | 24.047 | 22 | 1.5163 / 64.1 |  |
| 11 | -50.384 | 51.008 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -1.18 |  | 0.012 | printed | Second example in text.md |
| magnification_2 | magnification | position 2 | -0.82 |  | 0.01 | printed | Second example in text.md |
| bf_1 | distance of the image from the last surface | position 1 | 51.008 | mm | 1 | printed | Example 2 in text.md |
| bf_2 | distance of the image from the last surface | position 2 | 51.008 | mm | 1 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints 1.20 and 0.84 times in the description of the example.
- The paraxial image lies 50.11 and 50.12 mm behind the last surface, 0.9 mm in front of the printed
  51.008 mm in both settings. The place is the same in both, as it must be.
- The eyepiece and the fiber plate of this example are not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
