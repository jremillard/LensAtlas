# Oil immersion condenser for polarizing microscopes, NA 1.3, with rectifier, Table 7

- lens: US6137626A/table-7
- source: US6137626A
- example: Table 7, in text.md
- type: microscope condenser
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

An oil immersion condenser by Olympus for a polarizing microscope. It lights the specimen from below
with a cone of light of NA 1.3. In front of it sits a "rectifier": a hollow and a round lens face
each other over a thin curved gap, which turns the plane of polarization, and a half-wave plate. A
second pair of the same kind takes away the remaining phase difference.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 24.76.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.80518 / 25.4 |  |
| 2 | 37.86 | 0.5 | air |  |
| 3 | 37.86 | 8 | 1.80518 / 25.4 |  |
| 4 | infinity | 6 | air |  |
| 5 | infinity | 4 | 1.51633 / 64.1 |  |
| 6 | 38.63 | 0.5 | air |  |
| 7 | 38.63 | 8 | 1.51633 / 64.1 |  |
| 8 | infinity | 8.4 | air |  |
| 9 | 43.66 | 9 | 1.56873 / 63.2 |  |
| 10 | -21.71 | 1.9 | 1.78472 / 25.7 |  |
| 11 | -61.47 | 0.3 | air |  |
| 12 | 12.79 | 6.4 | 1.58913 / 61.0 |  |
| 13 | 24.9 | 0.3 | air |  |
| 14 | 7.07 | 8 | 1.62041 / 60.3 |  |
| 15 | -34.01 | 1.1 | 1.72825 / 28.5 |  |
| 16 | infinity | 0.5 | 1.515 / 43.1 | Oil |
| 17 | infinity | 1.2 | 1.5233 / 58.9 | Slide glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last lens face, in the slide glass | parallel light | 1.2 | mm | 0.06 | printed | table 7, thickness of the slide glass |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focus: with parallel light it falls on the far face of the slide glass, 1.2 mm thick, as it must
  for a condenser. This proves the table. No focal length is printed.
- Numerical aperture: 1.3, printed in the text; it is reached behind oil.
- The purpose of the patent is a coating that keeps the phase difference between the two
  polarizations small. Its layers are in Tables 2 to 4 and 8 to 10 of the text.
- Stop: not given in the text. The front face is a choice. The aperture is twice the focal length
  times 1.3.
- The table lists the half-wave plate as surfaces 5 and 6 without a thickness or index. It is left
  out here, so the air space around it runs from the rectifier to the next lens.
- Aperture used here: NA 1.25. The outermost rays at 1.3 are a choice of the maker.
- The table was read by an AI from the text of the patent and traced before it was taken.
