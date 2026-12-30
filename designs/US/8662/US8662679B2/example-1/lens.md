# Anamorphic projection zoom lens at its wide end, 21 elements, 28.094 mm

- lens: US8662679B2/example-1
- source: US8662679B2
- example: Example 1, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.094
- wavelength_um: 0.5876
- reading: AI

## Description

An anamorphic projection zoom lens by Seiko Epson at its wide end, from the patent "Projection system
and projector including the same". It has 21 elements. Four of them are cylinder lenses near the
display: they stretch the picture, so the focal length is 28.094 mm in height and 21.348 mm in width.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2200 from surface 1, calculated.
- Stop: surface 17.
- F-number 4.09 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image: surface 39, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 88.841 | 9.85 | 1.533498 / 73.348 |  |
| 2 | sphere | 708.771 | 1.38 | air |  |
| 3 | sphere | 50.381 | 5.54 | 1.834807 / 42.7137 |  |
| 4 | sphere | 27.432 | 7.7 | air |  |
| 5 | sphere | 73.014 | 2.81 | 1.714084 / 53.1945 |  |
| 6 | sphere | 31.515 | 7.94 | air |  |
| 7 | sphere | 564.765 | 3.02 | 1.697403 / 55.4447 |  |
| 8 | sphere | 41.483 | 27.151 | air |  |
| 9 | sphere | -124.147 | 2.5 | 1.799972 / 44.9972 |  |
| 10 | sphere | 45.064 | 7.04 | 1.660553 / 33.1951 |  |
| 11 | sphere | -63.33 | 0.2 | air |  |
| 12 | sphere | 372.446 | 5.7 | 1.685991 / 31.1162 |  |
| 13 | sphere | -131.915 | 30.302 | air |  |
| 14 | sphere | -46.961 | 2.65 | 1.813225 / 44.077 |  |
| 15 | sphere | -189.952 | 4.28 | 1.682055 / 41.6135 |  |
| 16 | sphere | -37.302 | 3.83 | air |  |
| 17 | sphere | infinity | 18.215 | air | stop |
| 18 | sphere | 77.17 | 2.5 | 1.820557 / 35.2023 |  |
| 19 | sphere | 34.783 | 6.44 | 1.63125 / 60.5188 |  |
| 20 | sphere | -76.077 | 0.12 | air |  |
| 21 | sphere | -69.578 | 2.5 | 1.81085 / 37.4065 |  |
| 22 | sphere | 82.612 | 5.06 | 1.605659 / 63.0624 |  |
| 23 | sphere | -73.663 | 2.1 | air |  |
| 24 | toroid | y: 53.5, x: infinity | 5.85 | 1.834807 / 42.7137 |  |
| 25 | toroid | y: -41.089, x: infinity | 1.6 | 1.763554 / 29.3591 |  |
| 26 | toroid | y: 119.745, x: infinity | 12.04 | air |  |
| 27 | toroid | y: -63.044, x: infinity | 1.89 | 1.721355 / 28.8186 |  |
| 28 | toroid | y: -35.88, x: infinity | 1.1 | 1.496999 / 81.5459 |  |
| 29 | toroid | y: 35.535, x: infinity | 10 | air |  |
| 30 | sphere | 118.253 | 2.5 | 1.719018 / 52.5823 |  |
| 31 | sphere | 29.302 | 8.58 | 1.496999 / 81.5459 |  |
| 32 | sphere | -84.104 | 3.56 | air |  |
| 33 | sphere | -27.43 | 5.55 | 1.7303 / 30.0889 |  |
| 34 | sphere | -43.08 | 0.51 | air |  |
| 35 | sphere | -256.893 | 6.18 | 1.807655 / 44.4554 |  |
| 36 | sphere | -43.079 | 1 | air |  |
| 37 | sphere | infinity | 36 | 1.51633 / 64.142 | plane plate |
| 38 | sphere | infinity | 24.87 | air |  |
| 39 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_yz | focal length in the YZ plane |  | 28.094 | mm | 0.112 | printed | Tables 1 and 2 |
| f_xz | focal length in the XZ plane |  | 21.348 | mm | 0.09 | printed | Tables 1 and 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Only the wide end is given here. Table 2 has the spaces 8, 13 and 17 for three positions, but not
  the space 20 behind the third lens group, which also changes (0.12 at the wide end, about 12 and
  27 at the others). Without it the middle and the telephoto position do not work.
- The table prints 13.95 behind the prism. At the wide end the image lies at 24.87, in both planes at
  once for a screen about 2.2 m away. So 24.87 is used here.
- **Corrected:** the distance was 10.92 here. That is how far the image lies behind the printed
  place, not behind the prism.
- Surfaces 24 to 29 are cylinders: the first radius is in the YZ plane, the vertical one, the second
  in the XZ plane. They make the focal length 28.094 in the YZ plane and 21.348 in the XZ plane.
- Aperture: the patent prints F/4.09 in the YZ plane and F/3.10 in the XZ plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
