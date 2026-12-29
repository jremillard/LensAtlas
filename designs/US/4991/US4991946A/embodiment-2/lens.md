# Micro film reader printer lens, 33 mm F/5.6

- lens: US4991946A/embodiment-2
- source: US4991946A
- example: Embodiment 2, Table 2, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.0
- f_number: 5.6
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a machine that shows and prints pages from micro film, by Eastman Kodak. It is a Gauss
lens whose front pair is cemented, so that small errors in thickness matter less.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.0838 | 2.244 | 1.648/33.9 |  |
| 2 | 8.4996 | 3.858 | 1.713/53.8 |  |
| 3 | 29.7291 | 0.1 | air |  |
| 4 | 8.4996 | 2.186 | 1.620/36.4 |  |
| 5 | 6.424 | 3.911 | air |  |
| 6 | infinity | 4.483 | air | stop |
| 7 | -7.9185 | 1.092 | 1.625/35.6 |  |
| 8 | -99.5818 | 2.63 | 1.713/53.8 |  |
| 9 | -11.9576 | 0.1 | air |  |
| 10 | -111.548 | 3.164 | 1.734/51.7 |  |
| 11 | -18.9943 | 19.64681 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33 | mm | 0.132 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object at infinity: the patent does not print the magnification for this lens. The last thickness
  is calculated for it.
- The table was read by an AI from the text of the patent and traced before it was taken.
