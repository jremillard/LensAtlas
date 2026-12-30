# Waist level viewfinder with a roof mirror or prism, embodiment 3

- lens: US5270758A/embodiment-3
- source: US5270758A
- example: Third embodiment, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 12.52
- wavelength_um: 0.5876
- reading: AI

## Description

A small waist level finder by Olympus: one looks down on a bright picture that a two-lens objective
forms on a field lens. A roof mirror or roof prism turns the light up and swaps left and right. The
picture is upright. The prisms are listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 12.52 degrees.
- Image plane: none. The picture lies on the last lens and is seen from 250 mm behind it. The last
  surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.6611 | 3 | 1.49260 / 58.02 |  |
| 2 | 769.0945 | 2.8792 | air |  |
| 3 | 71.9588 | 1.2 | 1.49260 / 58.02 |  |
| 4 | 5.5953 | 2 | air | asphere |
| 5 | infinity | 29 | 1.49260 / 58.02 |  |
| 6 | -11.4776 | 250 | air | asphere |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 0 | 1.1479E-03 |
| 6 | 0 | 8.6028E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 250 | mm | 1 | printed | lens table |
| ratio_front | focal length of the first lens divided by that of the objective (surfaces 1 to 4) |  | 0.37 |  | 0.005 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The picture on the field lens is seen from 250 mm, which means -4.0 dioptres. The table gives
  -4.00.
- The text prints the conic constant with a formula that has a P; no value of P is given, so K is
  taken as 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
