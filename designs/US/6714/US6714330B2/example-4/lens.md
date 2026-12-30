# Film scanner lens with a swinging mirror inside, 14 elements

- lens: US6714330B2/example-4
- source: US6714330B2
- example: Example 4 in text.md
- type: scanner lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 67.294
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
- Stop: surface 14.
- Aperture: numerical aperture 0.068. This is at the film and belongs to the printed effective
  F-number of 5.0 at the sensor.
- Field: not given in the text. Use film points up to 11 mm from the axis for drawings.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -202.555 | 5 | 1.67339 / 29.25 | element 1 |
| 2 | 80.484 | 15 | 1.618 / 63.39 | element 2 |
| 3 | -44.412 | 10.7 | air |  |
| 4 | -34.397 | 5 | 1.74 / 31.72 | element 3 |
| 5 | 47.267 | 20 | 1.8335 / 21 | element 4 |
| 6 | -111.845 | 0.95 | air |  |
| 7 | 70.466 | 11 | 1.618 / 63.39 | element 5 |
| 8 | -43.286 | 2 | 1.74 / 31.72 | element 6 |
| 9 | -107.883 | 0.5 | air |  |
| 10 | 30.328 | 9 | 1.78831 / 47.32 | element 7 |
| 11 | 759.423 | 2 | 1.74 / 31.72 | element 8 |
| 12 | 20.524 | 30 | air |  |
| 13 | infinity | 13 | air | turning mirror, drawn straight |
| 14 | infinity | 4.5 | air | stop |
| 15 | 19.553 | 4 | 1.8335 / 21 | element 9 |
| 16 | 25.954 | 3.49 | air |  |
| 17 | 19.469 | 3 | 1.618 / 63.39 | element 10 |
| 18 | -56.217 | 1.5 | air |  |
| 19 | -35.333 | 2.67 | 1.67339 / 29.25 | element 11 |
| 20 | 11.612 | 1.5 | air |  |
| 21 | 12.549 | 6 | 1.48749 / 70.44 | element 12 |
| 22 | 14.527 | 6.72 | air |  |
| 23 | 39.772 | 3 | 1.618 / 63.39 | element 13 |
| 24 | -180.197 | 6.47 | air |  |
| 25 | 18.515 | 3 | 1.8335 / 21 | element 14 |
| 26 | 19.184 | 20.00331 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| condition_3 | power of the first cemented lens divided by the power of the front half, absolute value | surfaces 1 to 3 and 1 to 12 | 0.88 |  | 0.004 | printed | table of the conditions in text.md |
| condition_5 | distance between the first cemented lens and the next one, times the power of the front half | surfaces 1 to 12 | 0.128 |  | 0.002 | printed | table of the conditions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The turning mirror stands at 45 degrees between the two halves of the lens and swings by 6.1
  degrees to each side, so that a line of the film moves over a line sensor. The light goes straight
  on here. With the mirror in the middle position only the part of the film near the axis along the
  scan is seen.
- The front half makes the light of a film point parallel (its focal length is 83.41 mm,
  calculated), the rear half (56.70 mm) focuses it on the sensor. The magnification is -0.676. These
  numbers are not printed.
- Fans of rays through the stop at the printed F-number were traced for four film points up to 11.7
  mm from the axis. Each fan comes together within 2.5 um (rms).
- The patent prints r12 = 20.24, with two decimals where its other radii have three. A digit is
  lost: with 20.524 the front half has the focal length of the four other examples (83.40), the
  printed conditions (3) and (5) of 0.880 and 0.128 follow (with 20.24: 0.908 and 0.124), and the
  fans are five times sharper. Read as 20.524.
- The table was read by an AI from the text of the patent and traced before it was taken.
