# Copier lens with a beam splitter inside, 8 elements, 230 mm, f/5.6

- lens: US4159166A/example
- source: US4159166A
- example: Example
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 230
- f_number: 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A symmetric lens for color copiers. Two glass plates in its middle carry a half-transparent mirror,
so that one lens sends the picture to two drums. The light that passes through is given here. From
the patent "Beam splitting lens assembly".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is the paraxial image distance for an object at infinity. The
  machine copies at about natural size.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.785 | 12.929 | 1.63854 / 55.5 |  |
| 2 | -180.012 | 4.241 | 1.58267 / 46.5 |  |
| 3 | 39.4143 | 3.534 | air |  |
| 4 | 56.557 | 7.486 | 1.56883 / 56 |  |
| 5 | 84.235 | 3.473 | air |  |
| 6 | infinity | 2 | 1.5231 / 58.8 |  |
| 7 | infinity | 2 | 1.5231 / 58.8 | beam splitter, stop |
| 8 | infinity | 3.473 | air |  |
| 9 | -84.235 | 7.486 | 1.56883 / 56 |  |
| 10 | -56.557 | 3.534 | air |  |
| 11 | -39.4143 | 4.241 | 1.58267 / 46.5 |  |
| 12 | 180.012 | 12.929 | 1.63854 / 55.5 |  |
| 13 | -52.785 | 199.655 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 230 | mm | 0.92 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints one half of the lens, V1 to V6. The other half is its mirror image, as the text
  says.
- **Misprint corrected:** V2 is printed as 180.012 without a sign. With -180.012, a doublet of a
  biconvex and a biconcave lens, the focal length is 229.97 mm (printed 230). With the printed sign
  it is 292.6 mm.
- V5 is printed as 84.235 in the table and as 89.235 in the claim. Only the first one gives the
  printed focal length.
- Stop: the beam splitter in the middle. Its size is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
