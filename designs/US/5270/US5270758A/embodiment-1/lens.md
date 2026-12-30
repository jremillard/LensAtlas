# Waist level viewfinder with a roof mirror or prism, embodiment 1

- lens: US5270758A/embodiment-1
- source: US5270758A
- example: First embodiment, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 11.035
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
- Half field: 11.035 degrees.
- Image plane: none. The picture lies on the last lens and is seen from 250 mm behind it. The last
  surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8 | 2.6 | 1.49260 / 58.02 |  |
| 2 | -25.5826 | 2.2429 | air |  |
| 3 | -12.4311 | 1.2 | 1.49260 / 58.02 |  |
| 4 | 12.4311 | 25.8905 | air |  |
| 5 | 110 | 4 | 1.49260 / 58.02 |  |
| 6 | -16.7012 | 250 | air |  |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 250 | mm | 1 | printed | lens table |
| ratio_front | focal length of the first lens divided by that of the objective (surfaces 1 to 4) |  | 0.3 |  | 0.005 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The picture on the field lens is seen from 250 mm, which means -4.0 dioptres. The table gives
  -4.00.
- The table was read by an AI from the text of the patent and traced before it was taken.
