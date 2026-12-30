# Film scanner lens with a swinging mirror inside, 15 elements

- lens: US6714330B2/example-2
- source: US6714330B2
- example: Example 2 in text.md
- type: scanner lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.777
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
- Stop: surface 18.
- Aperture: numerical aperture 0.068. This is at the film and belongs to the printed effective
  F-number of 5.0 at the sensor.
- Field: not given in the text. Use film points up to 11 mm from the axis for drawings.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -240.881 | 5 | 1.67339 / 29.25 | element 1 |
| 2 | 48.112 | 10.98 | 1.618 / 63.39 | element 2 |
| 3 | -51.267 | 18.72 | air |  |
| 4 | -34.071 | 5 | 1.67339 / 29.25 | element 3 |
| 5 | 49.737 | 1.71 | air |  |
| 6 | 69.807 | 8.86 | 1.8335 / 21 | element 4 |
| 7 | -42.348 | 0.5 | air |  |
| 8 | -52.992 | 2 | 1.67339 / 29.25 | element 5 |
| 9 | -97.001 | 0.5 | air |  |
| 10 | 43.391 | 9.07 | 1.618 / 63.39 | element 6 |
| 11 | -57.547 | 0.5 | air |  |
| 12 | -69.091 | 2 | 1.74 / 31.72 | element 7 |
| 13 | 175.888 | 0.5 | air |  |
| 14 | 32.474 | 5.27 | 1.78831 / 47.32 | element 8 |
| 15 | -340.116 | 2 | 1.74 / 31.72 | element 9 |
| 16 | 22.354 | 30 | air |  |
| 17 | infinity | 13 | air | turning mirror, drawn straight |
| 18 | infinity | 4.5 | air | stop |
| 19 | 13.417 | 4 | 1.8335 / 21 | element 10 |
| 20 | 12.25 | 5.88 | air |  |
| 21 | 15.255 | 3 | 1.618 / 63.39 | element 11 |
| 22 | -103.932 | 1.5 | air |  |
| 23 | -27.71 | 4 | 1.67339 / 29.25 | element 12 |
| 24 | 13.714 | 2 | air |  |
| 25 | 16.057 | 6 | 1.48749 / 70.44 | element 13 |
| 26 | 21.02 | 1 | air |  |
| 27 | 100.722 | 4 | 1.618 / 63.39 | element 14 |
| 28 | -45.399 | 8.06 | air |  |
| 29 | 26.041 | 6 | 1.8335 / 21 | element 15 |
| 30 | 36.22 | 24.45726 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| condition_3 | power of the first cemented lens divided by the power of the front half, absolute value | surfaces 1 to 3 and 1 to 16 | 0.711 |  | 0.004 | printed | table of the conditions in text.md |
| condition_5 | distance between the first cemented lens and the next one, times the power of the front half | surfaces 1 to 16 | 0.224 |  | 0.002 | printed | table of the conditions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The turning mirror stands at 45 degrees between the two halves of the lens and swings by 6.1
  degrees to each side, so that a line of the film moves over a line sensor. The light goes straight
  on here. With the mirror in the middle position only the part of the film near the axis along the
  scan is seen.
- The front half makes the light of a film point parallel (its focal length is 83.39 mm,
  calculated), the rear half (56.70 mm) focuses it on the sensor. The magnification is -0.680. These
  numbers are not printed.
- Fans of rays through the stop at the printed F-number were traced for four film points up to 11.7
  mm from the axis. Each fan comes together within 1.5 um (rms).
- The table was read by an AI from the text of the patent and traced before it was taken.
