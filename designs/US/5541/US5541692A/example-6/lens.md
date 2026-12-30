# Triplet with rear diaphragm for a camera with a bent film, f = 29.29 mm, F/5.7

- lens: US5541692A/example-6
- source: US5541692A
- example: Example 6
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
- Image plane: a film bent along its length with the radius -110. The patent does not print its
  distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.508 | 1.9 | 1.74400 / 44.7 |  |
| 2 | 27.754 | 0.6 | air |  |
| 3 | -34.272 | 0.7 | 1.78470 / 26.2 |  |
| 4 | 11.46 | 0.85 | air |  |
| 5 | 113.61 | 1.1 | 1.83400 / 37.2 |  |
| 6 | -16.965 | 0.35 | air |  |
| 7 | infinity | 25.06326 | air | diaphragm, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.29 | mm | 0.117 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 5 is printed as 11.361. With 113.61 the focal length fits, with the printed
  value it is 11.2 mm. So the decimal point is taken to be one digit too far left.
- Field: half the printed diagonal of the picture, 43.2 mm.
- The film is a part of a cylinder; its ends are nearer to the lens. In the short direction it is
  straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
