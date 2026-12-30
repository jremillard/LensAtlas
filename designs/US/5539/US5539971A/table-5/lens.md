# Objective of a disposable endoscope, seven plastic lenses

- lens: US5539971A/table-5
- source: US5539971A
- example: Table 5, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.813
- wavelength_um: 0.5461
- reading: AI

## Description

A wide-angle objective made only of molded plastic: a negative front lens, a weak pair, and two
equal air-spaced pairs that face each other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The patent prints no Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.493795 | acrylic |
| 2 | 3.1554 | 6.463 | air |  |
| 3 | 499.44 | 0.787 | 1.595010 | polystyrene |
| 4 | 20.0274 | 0.127 | air |  |
| 5 | 18.7848 | 2.54 | 1.493795 | acrylic |
| 6 | -6.5809 | 0.127 | air |  |
| 7 | 9.3673 | 2.54 | 1.493795 | acrylic |
| 8 | -4.3228 | 0.127 | air |  |
| 9 | -4.1407 | 0.787 | 1.590081 | polycarbonate |
| 10 | -17.0259 | 0.254 | air |  |
| 11 | 17.0259 | 0.787 | 1.590081 | polycarbonate |
| 12 | 4.1407 | 0.127 | air |  |
| 13 | 4.3228 | 2.54 | 1.493795 | acrylic |
| 14 | -9.3673 | 6.129 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 6.129 | mm | 0.07 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Corrected misprint: the last radius (O) is printed as 9.3673, without a minus sign. The last two
  pairs are mirror images of each other (H is +9.3673). With -9.3673 the image is 6.07 behind the
  last surface, printed is 6.129; as printed there is no real image.
- The focal length is calculated.
- The patent gives air the index 1.0003. Here air is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
