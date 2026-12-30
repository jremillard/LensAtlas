# Laser scanning lens with free-form faces for four colors, 2 elements

- lens: US6084699A/post-deflection-optics
- source: US6084699A
- example: Tables 4 and 5A to 5D, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, tilted and decentered, mirror, freeform XY polynomial
- materials: refractive index
- configurations: 5
- object: infinity
- half_field_deg: 29
- wavelength_um: 0.78
- reading: AI

## Description

The lens behind the polygon of a color copier by Toshiba. Two large plastic lenses serve all beams
of the four colors at once; their faces are polynomials in x and y without symmetry along the scan
line, because the beam comes in from one side and the face of the polygon moves while it turns.
Mirrors behind the lens, which are left out here, send the colors to their drums.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Biconic with XY polynomial: z = (cy y² + cx x²) / (1 + sqrt(1 - cy² y² - cx² x²)) + sum of the
  coefficients times x^m y^n, with cx and cy one over the radii.
- The patent has the light run from + to - along z. Here it runs towards +z, so all curvatures and
  terms have the other sign.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- Refractive index: at the wavelength of the laser. The text names only PMMA and BK7; 1.4875 and
  1.5136 are assumptions.

## System

- Object at infinity.
- Stop: surface 4.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Field: not given in the lens table. See the notes. See the positions.
- Wavelengths: 0.78 um. The main one is 0.78 um. It is an assumption, the usual laser.
- Image: surface 13, plane.

| position | a | b |
|---|---|---|
| 1 | 25.5 | -25.5 |
| 2 | 33 | -33 |
| 3 | 40 | -40 |
| 4 | 47 | -47 |
| 5 | 54.5 | -54.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 100 | air | start plane in the incoming beam |
| 2 | coordinate break |  | -26.28 |  | to the axis of the lens |
| 3 | coordinate break |  | 33 |  | the polygon turns about its center |
| 4 | sphere | infinity | -33 | mirror | face of the polygon |
| 5 | coordinate break |  | 26.28 |  | back to the direction of the axis |
| 6 | coordinate break |  | 36.7780266 |  | to the first face, shifted by 4.364 |
| 7 | biconic with XY polynomial | y: -52.73315967, x: 43.16354235 | 6.5294938 | 1.4875 |  |
| 8 | biconic with XY polynomial | y: -48.22391327, x: -83.86517834 | 105.4906235 | air |  |
| 9 | biconic with XY polynomial | y: -292.423312, x: 219.876869 | 6.0077405 | 1.4875 |  |
| 10 | biconic with XY polynomial | y: -466.8098217, x: -55.63684717 | 2.9985602 | air |  |
| 11 | sphere | infinity | 2 | 1.5136 | cover glass |
| 12 | sphere | infinity | 170 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| term | surface 7 | surface 8 | surface 9 | surface 10 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^1 | 0.03 | 0.059 | -0.016 | -0.011 |
| x^2 y^1 | -6.3E-05 | -7.41E-05 | 2.5E-05 | 1.81E-05 |
| x^0 y^3 | -2.75E-05 | -1.47E-05 | 3.05E-06 | 3.12E-06 |
| x^4 y^0 | -4.58E-04 | -3.58E-04 | 6.25E-06 | 1.01E-05 |
| x^2 y^2 | 4.56E-07 | 2.86E-06 | -5.27E-07 | -2.52E-07 |
| x^0 y^4 | 5.41E-06 | 4.75E-06 | 2.57E-07 | 6.22E-08 |
| x^4 y^1 | 5.97E-06 | 1.37E-06 | 5.97E-08 | 6.82E-08 |
| x^2 y^3 | -2.51E-08 | -7.25E-08 | -1.36E-09 | -6.63E-10 |
| x^0 y^5 | 7.18E-09 | -9.18E-09 | -4.42E-10 | -4.3E-10 |
| x^6 y^0 | 6.17E-06 | 5.14E-05 | 1.22E-08 | 2.15E-08 |
| x^4 y^2 | -6.1E-08 | 2.5E-07 | 2.98E-10 | -1.61E-10 |
| x^2 y^4 | -1.03E-09 | 4.4E-09 | -7.55E-11 | -1.39E-11 |
| x^0 y^6 | 3.97E-10 | 1.09E-09 | -1.42E-11 | 1.8E-13 |
| x^6 y^1 | -9.02E-07 | -2.42E-07 | 1.26E-10 | -8.1E-11 |
| x^4 y^3 | -4.08E-08 | 1.22E-08 | -1.65E-11 | -1.98E-11 |
| x^2 y^5 | 1.03E-10 | 4.55E-11 | -4.2E-13 | -4.05E-13 |
| x^0 y^7 | -3.53E-11 | -1.24E-11 | -2.66E-14 | -6.1E-15 |
| x^8 y^0 | 8.19E-09 | -1.49E-06 | -1.1E-10 | -1.22E-10 |
| x^6 y^2 | 6.46E-08 | -4.41E-08 | 2.71E-12 | -3.66E-12 |
| x^4 y^4 | 2.11E-09 | 8.21E-11 | 6.53E-14 | 3.41E-14 |
| x^2 y^6 | -7.45E-12 | -1.31E-11 | 1.84E-14 | 1.85E-15 |
| x^0 y^8 | 7.41E-13 | 2.55E-13 | 7.79E-16 | -1.86E-16 |
| x^8 y^1 | 1.88E-08 | 2.29E-08 | -5.84E-13 | -1.52E-12 |
| x^6 y^3 | 4.43E-09 | 1.56E-09 | -6.67E-14 | -2.91E-14 |
| x^4 y^5 | -1.67E-11 | 9.38E-11 | -3.01E-17 | 1.2E-15 |
| x^2 y^7 | 2.59E-13 | 4.38E-13 | -8.66E-17 | -3.12E-17 |
| x^0 y^9 | 1.16E-14 | -1.49E-15 | -1.77E-18 | -4.47E-18 |
| x^8 y^2 | -1.22E-09 | -2.95E-10 | -7.42E-14 | 7.17E-15 |
| x^6 y^4 | -2.38E-10 | 3.51E-11 | -6.18E-17 | 6.6E-16 |
| x^4 y^6 | -2.56E-12 | 1.7E-12 | -1.21E-17 | 1.06E-17 |
| x^2 y^8 | 3.18E-15 | 2.87E-15 | 1.05E-18 | 1.83E-18 |
| x^0 y^10 | -7.48E-16 | -2.39E-16 | 1.71E-20 | 6.12E-20 |
| x^8 y^3 | -7.25E-11 | -1.06E-10 | 5.44E-16 | 6.57E-16 |
| x^6 y^5 | -3.48E-12 | 7.16E-13 | 6.16E-18 | -4.83E-18 |
| x^4 y^7 | 4.78E-14 | 5.24E-14 | 5.55E-19 | 1.04E-19 |
| x^2 y^9 | -7.31E-18 | 3.3E-17 | -3.8E-21 | -1.35E-20 |
| x^8 y^4 | 2.77E-12 | 4.17E-12 | 8.17E-18 | -4.4E-18 |
| x^6 y^6 | 2.36E-13 | 9.04E-14 | -7.99E-20 | -2.27E-20 |
| x^4 y^8 | -5.85E-16 | -2.05E-15 | -7.01E-22 | -1.52E-21 |
| x^2 y^10 | -5.1E-18 | -7.03E-18 | -9.74E-24 | 5.53E-23 |
| x^6 y^7 | 1.97E-15 | 5.47E-15 | 2.75E-22 | 7.17E-22 |
| x^4 y^9 | 2.45E-16 | -3.82E-17 | -3.37E-23 | 1.36E-24 |
| x^6 y^8 | -4.73E-17 | -1.75E-16 | 2.15E-25 | 3.48E-24 |
| x^4 y^10 | -6.79E-18 | 2.77E-18 | 1.54E-25 | 9.05E-26 |
| x^6 y^9 | 1.23E-18 | 1.16E-18 | -9.22E-26 | -1.64E-26 |
| x^6 y^10 | -1.38E-19 | -5.47E-21 | -1.15E-27 | -2.08E-27 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 100 | 0 | 0 | decenter first |
| 3 | 0 | 20.02 | a | 0 | 0 | decenter first |
| 5 | 0 | 0 | b | 0 | 0 | decenter first |
| 6 | 0 | -24.384 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| t | distance from the cover glass to the drum, taken as the place where the light of the printed kind of beam is sharp along the scan line | position 3 | 170 | mm | 4 | printed | Table 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The beam meets the polygon at 80 degrees to the axis of the lens (separation angle 0.698 rad,
  twice). The center of the polygon lies at (26.28, 20.02) mm and its faces are 33 mm from it (Table
  1). Position 3 is the middle of the scan; the polygon turns by 14.5 degrees to each side (field
  angle 1.012 rad).
- The beam in front of the polygon converges along the scan line. How strongly is not printed: with
  a beam that would meet 394 mm behind the polygon the light is sharp on the drum over the whole
  line. Across the line it is parallel at the laser side and has a line focus on the polygon.
- Check with that beam: along the scan line the focus is 4.3 mm in front of the drum to 3.0 mm
  behind it, across it 10.4 to 20.9 mm in front of the drum. The beam lands between -153.3 and 166.5
  mm.
- Two misprints are corrected. The term y⁴ of the first face is printed -5.41E-9; it is taken as
  -5.41E-6, without which the light is not sharp anywhere away from the middle. The curvature CUX of
  the last face is printed -0.0179737; it is taken as +0.0179737: with the minus sign the focus
  across the line is 260 mm away from the drum.
- The cover glass of 2 mm is tilted for each color, and the last distance is 170.0 to 170.3 mm; the
  table has it untilted.
- US6337757B1, US6452709B1, US6061162A, US6104519A, US6683708B2, US6055084A, US6201625B1 and
  US6219167B1 print the same lens.
- Field: the patent prints an effective field angle of 1.01237 rad, 58.0 degrees for the whole scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
