# Endoscope with one rod relay and eyepiece, 80 degrees

- lens: US6049422A/embodiment-1
- source: US6049422A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

The optics of a stiff endoscope with one relay stage only, by Olympus. A short wide-angle objective
looks 80 degrees wide, and long glass rods carry the picture out of the body. An eyepiece shows the
picture to the eye. The second lens surface is aspheric against distortion. From the patent "Optical
system for non-flexible endoscopes".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 65 from surface 1.
- Stop: 20.9409 behind surface 5, as printed in the patent.
- Numerical aperture at the object 0.0051.
- Half field: 40 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.7682 / 71.7 |  |
| 2 | infinity | 0.35 | air |  |
| 3 | infinity | 0.5 | 1.78472 / 25.76 |  |
| 4 | 3.7911 | 1.45 | air | asphere |
| 5 | infinity | 21.57 | 1.883 / 40.76 |  |
| 6 | infinity | 12.86 | 1.48749 / 70.23 |  |
| 7 | -15.26 | 1 | air |  |
| 8 | 19.566 | 9.46 | 1.48749 / 70.23 |  |
| 9 | -14.611 | 1.5 | 1.84666 / 23.78 |  |
| 10 | -24.469 | 2 | air |  |
| 11 | infinity | 27.65 | 1.72916 / 54.68 |  |
| 12 | -9.205 | 1.5 | 1.834 / 37.16 |  |
| 13 | -33.158 | 1 | air |  |
| 14 | 9.813 | 3.5 | 1.48749 / 70.23 |  |
| 15 | -9.813 | 1.5 | 1.84666 / 23.78 |  |
| 16 | 9.813 | 8.65 | 1.72916 / 54.68 |  |
| 17 | infinity | 8.65 | 1.72916 / 54.68 | first picture |
| 18 | infinity | 2 | air |  |
| 19 | 38.839 | 45 | 1.6228 / 57.05 |  |
| 20 | infinity | 2 | air |  |
| 21 | infinity | 40.5 | 1.6228 / 57.05 |  |
| 22 | -13.342 | 2 | 1.883 / 40.76 |  |
| 23 | -51.606 | 1.5 | air |  |
| 24 | 35.607 | 16 | 1.5927 / 35.31 |  |
| 25 | -35.607 | 1.5 | air |  |
| 26 | 51.606 | 2 | 1.883 / 40.76 |  |
| 27 | 13.342 | 40.5 | 1.6228 / 57.05 |  |
| 28 | infinity | 2 | air |  |
| 29 | infinity | 45 | 1.6228 / 57.05 |  |
| 30 | -38.839 | 7.0004 | air |  |
| 31 | infinity | 27.77 | air | second picture |
| 32 | 34.013 | 2 | 1.84666 / 23.78 |  |
| 33 | 11.838 | 5 | 1.762 / 40.1 |  |
| 34 | -46.993 | -966.2002 | air |  |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 4 | -1.0128 | -5E-06 | -5E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height | height of the second picture, at surface 31 | field 40 degrees | 3.7 | mm | 0.03 | printed | head of the table |
| field_image | distance of the second picture behind surface 30 |  | 7.0004 | mm | 0.02 | printed | table, d30 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed numerical aperture, 0.076, is that of the light at the second picture. With the
  magnification of 0.0671 this is 0.0051 at the object.
- The length L = 95.19 from surface 1 to the first picture and L12 = 310.8404 to the second picture
  agree with the table.
- Behind the eyepiece the light leaves as from a point 0.97 m away, about -1 dioptre.
- The formula for the asphere is misprinted: the exponent of the root reads 1/12 instead of 1/2.
- The stop is not a part. It is a place inside the rod.
- The table was read by an AI from the text of the patent and traced before it was taken.
