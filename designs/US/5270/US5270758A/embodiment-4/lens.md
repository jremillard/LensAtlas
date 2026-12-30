# Waist level viewfinder with a roof mirror or prism, embodiment 4

- lens: US5270758A/embodiment-4
- source: US5270758A
- example: Fourth embodiment, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 11.395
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

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 11.395 degrees.
- Image plane: none. The picture lies on the last lens and is seen from 250 mm behind it. The last
  surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.3 | 4.2 | 1.49260 / 58.02 |  |
| 2 | 44.1741 | 3.8413 | air |  |
| 3 | -5.5091 | 26.1359 | 1.49260 / 58.02 |  |
| 4 | infinity | 0.5 | air |  |
| 5 | 28 | 5.2 | 1.49260 / 58.02 |  |
| 6 | -18.6134 | 250 | air |  |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 250 | mm | 1 | printed | lens table |
| ratio_front | focal length of the first lens divided by that of the objective (surfaces 1 to 4) |  | 0.34 |  | 0.005 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The picture on the field lens is seen from 250 mm, which means -4.0 dioptres. The table gives
  -4.00.
- Radius 2 is printed as -44.1741. With that the picture lies 21 mm in front of the last face and
  f_1F / f_1 is 0.54 instead of the printed 0.34. With +44.1741 both fit, so the minus sign is a
  misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
