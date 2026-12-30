# Zoom relay lens for a display worn on the head, 1.0 and 0.5 times, 10 elements

- lens: US6188521B1/example-1
- source: US6188521B1
- example: The numerical example of the first optical system in text.md
- type: relay lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 35.692 to 37.699
- magnification: -1 to -0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Canon from the patent "Displaying apparatus": it images a small display to an
intermediate picture that a second eyepiece system shows to the eye. Two equal halves face each
other and move to change the size of the picture between 1.0 and 0.5 times. A field lens stands at
each end.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.665 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.1
  at the object for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | d2 | d10 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 37.699 | -1 | 0.665 | 20.13 | 7.33 | 20.13 | 0.6650518 |
| 2 | 35.692 | -0.5 | 0.665 | 33.29 | 0.76 | 13.55 | 0.6631078 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.92 | 1.60311 / 60.7 | element 1 |
| 2 | -28.949 | d2 | air |  |
| 3 | -5.368 | 2.4 | 1.64769 / 33.8 | element 2 |
| 4 | -6.268 | 0.1 | air |  |
| 5 | 7.847 | 1.96 | 1.7725 / 49.6 | element 3 |
| 6 | -21.342 | 0.16 | air |  |
| 7 | -15.623 | 0.67 | 1.64769 / 33.8 | element 4 |
| 8 | 5.669 | 0.44 | air |  |
| 9 | 8.438 | 0.95 | 1.7725 / 49.6 | element 5 |
| 10 | 14.849 | d10 | air |  |
| 11 | -14.849 | 0.95 | 1.7725 / 49.6 | element 6 |
| 12 | -8.438 | 0.44 | air |  |
| 13 | -5.669 | 0.67 | 1.64769 / 33.8 | element 7 |
| 14 | 15.623 | 0.16 | air |  |
| 15 | 21.342 | 1.96 | 1.7725 / 49.6 | element 8 |
| 16 | -7.847 | 0.1 | air |  |
| 17 | 6.268 | 2.4 | 1.64769 / 33.8 | element 9 |
| 18 | 5.368 | d18 | air |  |
| 19 | 28.949 | 1.92 | 1.60311 / 60.7 | element 10 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -1 |  | 0.004 | printed | data of variable gaps in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.002 | printed | data of variable gaps in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an effective F-number of 2.8 at the magnification 1.0; it does not say how it is
  meant.
- The distances of the display and of the picture are not printed. With the display 0.668 mm in
  front of surface 1 both come out equal at both settings (0.67 mm), and the magnifications are
  -1.000 and -0.501, as printed.
- Rays with a numerical aperture of 0.1 at the magnification 1.0 meet within 0.1 mm; rays of the
  full printed F-number are much less sharp with these numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
