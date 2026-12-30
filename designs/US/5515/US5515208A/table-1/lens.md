# Endoscope objective with two cemented pairs, embodiment 1

- lens: US5515208A/table-1
- source: US5515208A
- example: Table 1, in text.md
- type: endoscope
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.1662
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective by Asahi (Pentax) for the tip of an endoscope. It makes a picture on the end of a
bundle of glass fibers. One hollow lens stands in front of the stop and two cemented pairs behind
it; the second pair is there to take away the color fringes at the edge of the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 5 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.02.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | 1.51633 / 64.1 |  |
| 2 | 0.676 | 0.07 | air |  |
| 3 | infinity | 0.3 | 1.84666 / 23.9 | stop |
| 4 | -10 | 0.84 | 1.72916 / 54.7 |  |
| 5 | -0.824 | 0.05 | air |  |
| 6 | 1.877 | 1.2 | 1.72916 / 54.7 |  |
| 7 | -0.95 | 0.3 | 1.84666 / 23.9 |  |
| 8 | -10.794 | 0.572 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object at 5 mm | -0.1662 |  | 0.0007 | printed | table 1 |
| image | image distance from the last surface | object at 5 mm | 0.572 | mm | 0.002 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. With 5 mm all three tables give the printed magnification and the
  printed image distance to the last digit.
- Stop: the text puts it between surfaces 2 and 3. No distance is printed; the flat front of the
  second lens is used here.
- Aperture and field: not printed. The aperture is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
