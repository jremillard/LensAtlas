# Triplet with rear diaphragm for a camera with a bent film, f = 29.3 mm, F/5.7

- lens: US5541692A/example-5
- source: US5541692A
- example: Example 5
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 5.7
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: AI

## Description

A simple three-lens objective by Konica for a very small camera for roll film. The diaphragm stands
behind the lens. The film is bent lengthwise like a part of a cylinder, because the sharp picture of
so simple a lens is bent too. All lenses are of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: a film bent along its length with the radius -130. The patent does not print its
  distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.611 | 2.5 | 1.69680 / 55.5 |  |
| 2 | 23.29 | 0.6 | air |  |
| 3 | -30.352 | 0.7 | 1.67270 / 32.1 |  |
| 4 | 10.872 | 0.85 | air |  |
| 5 | 41.592 | 1.2 | 1.74400 / 44.7 |  |
| 6 | -18.128 | 0.35 | air |  |
| 7 | infinity | 24.46586 | air | diaphragm, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.3 | mm | 0.117 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: half the printed diagonal of the picture, 43.2 mm.
- The film is a part of a cylinder; its ends are nearer to the lens. In the short direction it is
  straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
