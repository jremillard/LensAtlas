# Relay lens, 13 elements, -73.23 mm

- lens: US12724339B2/example-3
- source: US12724339B2
- example: Example 3, in text.md
- type: relay lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -73.23
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Canon from a patent on attachment optical systems. It has 13 elements. The focal
length is -73.23 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -10.14 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1429.
- Field: object heights up to 14.25.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.693 | 4.37 | 1.95375 / 32.3 | element 1 |
| 2 | -17.721 | 0.3 | air |  |
| 3 | -17.166 | 1.2 | 1.48749 / 70.2 | element 2 |
| 4 | 62.529 | 4.92 | 2.001 / 29.1 | element 3 |
| 5 | -138.5 | 35.59 | air |  |
| 6 | 884.609 | 8.5 | 1.963 / 24.1 | element 4 |
| 7 | -40.255 | 1.4 | 1.54814 / 45.8 | element 5 |
| 8 | 52.677 | 3.48 | air |  |
| 9 | 127.425 | 6.5 | 1.90043 / 37.4 | element 6 |
| 10 | -118.752 | 8.33 | air |  |
| 11 | infinity | 21.13 | 1.51633 / 64.1 | prism, unfolded |
| 12 | infinity | 21.13 | 1.51633 / 64.1 | prism, unfolded |
| 13 | infinity | 0 | air |  |
| 14 | infinity | 17.38 | 1.51633 / 64.1 | prism, unfolded |
| 15 | infinity | 17.38 | 1.51633 / 64.1 | prism, unfolded |
| 16 | infinity | 0.1 | air |  |
| 17 | 26.223 | 5.42 | 1.72916 / 54.7 | element 7 |
| 18 | -931.274 | 0.72 | air |  |
| 19 | 17.533 | 6.58 | 1.497 / 81.5 | element 8 |
| 20 | -197.011 | 0.1 | air |  |
| 21 | -141.451 | 0.8 | 1.86966 / 20 | element 9 |
| 22 | 11.189 | 14.4 | air |  |
| 23 | -12.411 | 1 | 1.6843 / 26.8 | element 10 |
| 24 | -191.115 | 0.66 | air |  |
| 25 | -46.049 | 4 | 1.94594 / 18 | element 11 |
| 26 | -19.523 | 0.1 | air |  |
| 27 | 358.638 | 4 | 1.53775 / 74.7 | element 12 |
| 28 | -18.82 | 0.1 | air |  |
| 29 | 29.467 | 3.18 | 1.59522 / 67.7 | element 13 |
| 30 | 88.228 | 34.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -73.23 | mm | -0.2909 | printed | lens table of Example 3 in text.md |
| m | magnification of the picture of the imaging lens |  | -0.6 |  |  | printed | lens table of Example 3 in text.md |
| bf | paraxial image from the last surface of the table |  | 34.75 | mm | 0.1 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The imaging lens in front, 50 mm long in focus, is not given. The table prints its place, 39.86 mm
  in front of surface 1. A thin lens there makes its picture 10.14 mm behind surface 1. That picture
  is the object here, so its distance is negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
