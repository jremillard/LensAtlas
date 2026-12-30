# Film scanner lens with a swinging mirror inside, 15 elements

- lens: US6714330B2/example-3
- source: US6714330B2
- example: Example 3 in text.md
- type: scanner lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.226
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Minolta that makes a picture of a strip of film on a line sensor with three color rows. A
mirror in the middle of the lens swings and moves the picture over the sensor. From the patent
"Scanning optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 16.
- Aperture: numerical aperture 0.068. This is at the film and belongs to the printed effective
  F-number of 5.0 at the sensor.
- Field: not given in the text. Use film points up to 11 mm from the axis for drawings.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -202.859 | 5 | 1.67339 / 29.25 | element 1 |
| 2 | 68.971 | 15 | 1.618 / 63.39 | element 2 |
| 3 | -50.708 | 18.9 | air |  |
| 4 | -38.535 | 5 | 1.67339 / 29.25 | element 3 |
| 5 | 43.944 | 16.65 | 1.8335 / 21 | element 4 |
| 6 | -67.607 | 0.57 | air |  |
| 7 | -87.488 | 5.93 | 1.67339 / 29.25 | element 5 |
| 8 | -193.041 | 0.5 | air |  |
| 9 | 57.498 | 10.8 | 1.618 / 63.39 | element 6 |
| 10 | -43.765 | 2 | 1.74 / 31.72 | element 7 |
| 11 | -473.216 | 0.5 | air |  |
| 12 | 28.465 | 7.06 | 1.78831 / 47.32 | element 8 |
| 13 | 2190.149 | 2.13 | 1.74 / 31.72 | element 9 |
| 14 | 19.784 | 30 | air |  |
| 15 | infinity | 13 | air | turning mirror, drawn straight |
| 16 | infinity | 4.5 | air | stop |
| 17 | 20.435 | 4 | 1.8335 / 21 | element 10 |
| 18 | 28.301 | 4.95 | air |  |
| 19 | 23.548 | 3.45 | 1.618 / 63.39 | element 11 |
| 20 | -36.096 | 1.5 | air |  |
| 21 | -25.425 | 2 | 1.67339 / 29.25 | element 12 |
| 22 | 13.784 | 1.5 | air |  |
| 23 | 14.186 | 6 | 1.48749 / 70.44 | element 13 |
| 24 | 15.802 | 10.9 | air |  |
| 25 | 34.838 | 5 | 1.618 / 63.39 | element 14 |
| 26 | -128.323 | 1.68 | air |  |
| 27 | 23.872 | 6 | 1.8335 / 21 | element 15 |
| 28 | 21.263 | 20.0108 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| condition_3 | power of the first cemented lens divided by the power of the front half, absolute value | surfaces 1 to 3 and 1 to 14 | 0.721 |  | 0.004 | printed | table of the conditions in text.md |
| condition_5 | distance between the first cemented lens and the next one, times the power of the front half | surfaces 1 to 14 | 0.227 |  | 0.002 | printed | table of the conditions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The turning mirror stands at 45 degrees between the two halves of the lens and swings by 6.1
  degrees to each side, so that a line of the film moves over a line sensor. The light goes straight
  on here. With the mirror in the middle position only the part of the film near the axis along the
  scan is seen.
- The front half makes the light of a film point parallel (its focal length is 83.40 mm,
  calculated), the rear half (56.70 mm) focuses it on the sensor. The magnification is -0.677. These
  numbers are not printed.
- Fans of rays through the stop at the printed F-number were traced for four film points up to 11.7
  mm from the axis. Each fan comes together within 1.4 um (rms).
- The table was read by an AI from the text of the patent and traced before it was taken.
