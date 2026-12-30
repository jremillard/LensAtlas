# Infrared lens, 4 elements, 1.699 mm, f/2

- lens: US10288851B2/embodiment-1
- source: US10288851B2
- example: Embodiment 1, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.699
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.699 mm at f/2, with a
half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.054 | air |  |
| 2 | infinity | -0.054 | air | stop |
| 3 | 0.927 | 0.397 | 1.5275 / 56.000 | asphere |
| 4 | 4.238 | 0.251 | air | asphere |
| 5 | -1.712 | 0.33 | 1.6157 / 23.970 | asphere |
| 6 | -0.76 | 0.246 | air | asphere |
| 7 | -0.627 | 0.43 | 1.5275 / 56.000 | asphere |
| 8 | -1.03 | 0.03 | air | asphere |
| 9 | 2.628 | 0.465 | 1.5275 / 56.000 | asphere |
| 10 | 2.938 | 0.278 | air | asphere |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.27466 | -3.9893E-01 | 7.8566E+00 | -8.4021E+01 | 4.4413E+02 | -1.2668E+03 | 1.6104E+03 |
| 4 | 63.662 | 1.688E-03 | -3.6812E+00 | 5.743E+00 | 1.7782E+01 | -2.5929E+02 | 4.6095E+02 |
| 5 | 1.8161 | -5.1411E-01 | 8.8049E+00 | -1.5882E+02 | 1.1206E+03 | -3.8795E+03 | 5.1072E+03 |
| 6 | -0.65277 | -1.2423E-01 | 1.7319E+00 | -1.0121E+01 | 2.9003E+01 | -1.6899E+00 | -2.6775E+01 |
| 7 | -0.4043 | -4.916E-01 | 7.9295E+00 | -4.2593E+01 | 1.2038E+02 | -1.624E+02 | 9.1947E+01 |
| 8 | 0.043858 | 1.2077E-01 | -1.2569E+00 | 2.5537E+00 | -2.1306E+00 | -2.8484E-01 | 1.2878E+00 |
| 9 | -22.341 | -4.4897E-02 | -5.7529E-01 | 7.2495E-01 | -3.5764E-01 | 8.4731E-02 | -8.4494E-03 |
| 10 | -181.95 | 1.6967E-01 | -1.0082E+00 | 1.3741E+00 | -9.1495E-01 | 2.9871E-01 | -3.7882E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.699 | mm | 0.01019 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.535, 1.636), but the printed focal lengths of the single
  lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5275 in place
  of 1.535, 1.6157 in place of 1.636. The plastics with these numbers have about such indices near
  0.94 µm. The lens is written with these calculated indices; the index of the filter plate is the
  printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
