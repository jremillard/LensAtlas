# Oil immersion condenser for polarizing microscopes, NA 1.3

- lens: US6137626A/table-1
- source: US6137626A
- example: Table 1, in text.md
- type: microscope condenser
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

An oil immersion condenser by Olympus for a polarizing microscope. It lights the specimen from below
with a cone of light of NA 1.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 25.01.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8.4 | air |  |
| 2 | 43.66 | 9 | 1.56873 / 63.2 |  |
| 3 | -21.71 | 1.9 | 1.78472 / 25.7 |  |
| 4 | -61.47 | 0.3 | air |  |
| 5 | 12.79 | 6.4 | 1.58913 / 61.0 |  |
| 6 | 24.9 | 0.3 | air |  |
| 7 | 7.07 | 8 | 1.62041 / 60.3 |  |
| 8 | -34.01 | 1.1 | 1.72825 / 28.5 |  |
| 9 | infinity | 0.5 | 1.515 / 43.1 | Oil |
| 10 | infinity | 1.2 | 1.5233 / 58.9 | Slide glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last lens face, in the slide glass | parallel light | 1.2 | mm | 0.06 | printed | table 1, thickness of the slide glass |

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
- Aperture used here: NA 1.25. The outermost rays at 1.3 are a choice of the maker.
- The table was read by an AI from the text of the patent and traced before it was taken.
