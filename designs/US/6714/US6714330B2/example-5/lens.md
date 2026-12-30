# Film scanner lens with a swinging mirror inside, 12 elements

- lens: US6714330B2/example-5
- source: US6714330B2
- example: Example 5 in text.md
- type: scanner lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 56.882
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
- Stop: surface 13.
- Aperture: numerical aperture 0.068. This is at the film and belongs to the printed effective
  F-number of 5.0 at the sensor.
- Field: not given in the text. Use film points up to 11 mm from the axis for drawings.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4116.921 | 2 | 1.8335 / 21 | element 1 |
| 2 | 30.233 | 11.78 | 1.618 / 63.39 | element 2 |
| 3 | -128.331 | 7 | air |  |
| 4 | -37.813 | 5 | 1.74 / 31.72 | element 3 |
| 5 | 90.115 | 12.14 | 1.8335 / 21 | element 4 |
| 6 | -54.53 | 0.5 | air |  |
| 7 | 48.656 | 15 | 1.618 / 63.39 | element 5 |
| 8 | -64.37 | 3.26 | 1.74 / 31.72 | element 6 |
| 9 | -218.994 | 0.88 | air |  |
| 10 | 25.751 | 8 | 1.8335 / 21 | element 7 |
| 11 | 18.652 | 30 | air |  |
| 12 | infinity | 13 | air | turning mirror, drawn straight |
| 13 | infinity | 4.5 | air | stop |
| 14 | 22.51 | 8 | 1.618 / 63.39 | element 8 |
| 15 | -44.563 | 2.61 | air |  |
| 16 | -29.747 | 5 | 1.84666 / 23.82 | element 9 |
| 17 | 23.336 | 12.33 | air |  |
| 18 | 94.078 | 4 | 1.8335 / 21 | element 10 |
| 19 | -36.841 | 12.75 | air |  |
| 20 | 26.392 | 5.42 | 1.618 / 63.39 | element 11 |
| 21 | -32.56 | 0.6 | air |  |
| 22 | -30.487 | 6 | 1.75 / 25.14 | element 12 |
| 23 | 23.34 | 20.74589 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| condition_3 | power of the first cemented lens divided by the power of the front half, absolute value | surfaces 1 to 3 and 1 to 11 | 0.188 |  | 0.004 | printed | table of the conditions in text.md |
| condition_5 | distance between the first cemented lens and the next one, times the power of the front half | surfaces 1 to 11 | 0.084 |  | 0.002 | printed | table of the conditions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The turning mirror stands at 45 degrees between the two halves of the lens and swings by 6.1
  degrees to each side, so that a line of the film moves over a line sensor. The light goes straight
  on here. With the mirror in the middle position only the part of the film near the axis along the
  scan is seen.
- The front half makes the light of a film point parallel (its focal length is 84.59 mm,
  calculated), the rear half (56.70 mm) focuses it on the sensor. The magnification is -0.675. These
  numbers are not printed.
- Fans of rays through the stop at the printed F-number were traced for four film points up to 11.7
  mm from the axis. Each fan comes together within 1.3 um (rms).
- The front half has a focal length of 84.59 mm here, not 83.4 as in the other examples, and
  condition (3) comes out as 0.191 instead of 0.188. The lens is sharp as printed, so the table is
  given as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
