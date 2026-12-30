# Film scanner lens with a swinging mirror inside, 16 elements

- lens: US6714330B2/example-1
- source: US6714330B2
- example: Example 1 in text.md
- type: scanner lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 83.946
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
- Stop: surface 21.
- Aperture: numerical aperture 0.068. This is at the film and belongs to the printed effective
  F-number of 5.0 at the sensor.
- Field: not given in the text. Use film points up to 11 mm from the axis for drawings.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.255 | 9 | 1.7545 / 51.57 | element 1 |
| 2 | -197.911 | 2.5 | 1.67339 / 29.25 | element 2 |
| 3 | 49.624 | 22.89 | air |  |
| 4 | 73.094 | 12 | 1.618 / 63.39 | element 3 |
| 5 | -56.042 | 1.5 | air |  |
| 6 | -53.916 | 4 | 1.67339 / 29.25 | element 4 |
| 7 | 43.252 | 2 | air |  |
| 8 | 52.205 | 10.49 | 1.8335 / 21 | element 5 |
| 9 | -59.216 | 1 | air |  |
| 10 | -59.339 | 2.5 | 1.67339 / 29.25 | element 6 |
| 11 | 295.777 | 1 | air |  |
| 12 | 33.245 | 9.85 | 1.618 / 63.39 | element 7 |
| 13 | -131.394 | 2 | air |  |
| 14 | -116.242 | 2.5 | 1.74 / 31.72 | element 8 |
| 15 | 28.824 | 2 | air |  |
| 16 | 27.762 | 4.76 | 1.78831 / 47.32 | element 9 |
| 17 | 110.88 | 1 | air |  |
| 18 | 24.041 | 2 | 1.74 / 31.72 | element 10 |
| 19 | 16.756 | 30 | air |  |
| 20 | infinity | 13 | air | turning mirror, drawn straight |
| 21 | infinity | 4.5 | air | stop |
| 22 | 21.064 | 2.5 | 1.8335 / 21 | element 11 |
| 23 | 30.406 | 5.68 | air |  |
| 24 | 103.496 | 3 | 1.618 / 63.39 | element 12 |
| 25 | -21.355 | 1.5 | air |  |
| 26 | -17.416 | 4 | 1.67339 / 29.25 | element 13 |
| 27 | 23.035 | 2 | air |  |
| 28 | 17.575 | 6 | 1.48749 / 70.44 | element 14 |
| 29 | 17.48 | 1.91 | air |  |
| 30 | 38.082 | 6 | 1.618 / 63.39 | element 15 |
| 31 | -42.455 | 14.74 | air |  |
| 32 | 18.131 | 6 | 1.8335 / 21 | element 16 |
| 33 | 15.603 | 20.00647 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| condition_3 | power of the first cemented lens divided by the power of the front half, absolute value | surfaces 1 to 3 and 1 to 19 | 0.347 |  | 0.004 | printed | table of the conditions in text.md |
| condition_5 | distance between the first cemented lens and the next one, times the power of the front half | surfaces 1 to 19 | 0.275 |  | 0.002 | printed | table of the conditions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The turning mirror stands at 45 degrees between the two halves of the lens and swings by 6.1
  degrees to each side, so that a line of the film moves over a line sensor. The light goes straight
  on here. With the mirror in the middle position only the part of the film near the axis along the
  scan is seen.
- The front half makes the light of a film point parallel (its focal length is 83.41 mm,
  calculated), the rear half (56.70 mm) focuses it on the sensor. The magnification is -0.674. These
  numbers are not printed.
- Fans of rays through the stop at the printed F-number were traced for four film points up to 11.7
  mm from the axis. Each fan comes together within 0.7 um (rms).
- The table was read by an AI from the text of the patent and traced before it was taken.
