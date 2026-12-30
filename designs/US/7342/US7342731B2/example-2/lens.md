# Wafer lens with a diffractive surface for phone cameras, 2.8 mm f/2.8, example 2

- lens: US7342731B2/example-2
- source: US7342731B2
- example: Example 2, Tables 3 and 4, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Electro-Mechanics for phones, from the patent "Wafer scale lens and optical
system having the same". Its two lenses are made many at once by molding plastic onto plates of
glass; a diffractive surface inside the first lens corrects the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.132 | 0.2 | 1.58 | stop, taken here, asphere |
| 2 | infinity | 0.5 | 1.474 |  |
| 3 | infinity | 0.05 | 1.58 |  |
| 4 | infinity | 0.02 | 1.47 | diffractive |
| 5 | 1.306 | 0.835 | air | asphere |
| 6 | 3.298 | 0.2 | 1.58 | asphere |
| 7 | infinity | 0.5 | 1.474 |  |
| 8 | infinity | 0.18 | 1.58 |  |
| 9 | 18.311 | 0.798 | air | asphere |

Materials are given by index; the patent prints no Abbe numbers for this example.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.085571 | -5.94E-03 | 4.0915E-02 | -3.4969E-02 |
| 5 | 0.66328 | 3.33272E-01 | -4.09667E-01 | 3.68373E-01 |
| 6 | -26.728599 | -1.8296E-02 | -2.653E-03 | 6.713E-03 |
| 9 | 92.63635 | -4.6498E-02 | -8.766E-03 | 1.851E-03 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 4 | -0.025648 | -0.080843 | 0.01469 | 1.085626 | -2.181123 | 1.444613 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.015 | printed | text |
| f2 | focal length of the second lens (surfaces 6 to 9) |  | 6.76 | mm | 0.035 | printed | text |
| ttl | distance from surface 1 to the image plane |  | 3.28 | mm | 0.012 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: C of surface 5 (the term with r^8) is printed 0.0368373 and taken as 0.368373.
  All other coefficients have six digits behind the point; with 0.368373 the blur at the edge of the
  field falls from 0.016 mm to 0.005 mm.
- Traced in space at f/2.8, points at 0, 10, 20 and 28 degrees are blurred over 0.9, 1.9, 4.4, 4.8
  micrometers rms. So the aspheric and the diffractive terms are right.
- The diffractive surface adds power: with it the focal length is 2.747, without it 3.033.
- The patent's formula of the phase stands only as a picture; the coefficients are taken as 2 pi /
  wavelength times the sum of a_i times r^(2 i), and the focal lengths of the text follow.
- The printed image height of 3.2 is the diagonal of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
