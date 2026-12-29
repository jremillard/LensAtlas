# Relay lens 10.7x corrected for five wavelengths, printed from the object

- lens: US4743094A/table-3
- source: US4743094A
- example: Table III, in text.md
- type: microscope relay lens
- elements: 4
- surfaces: sphere
- materials: calcium fluoride, Hoya LAC7
- configurations: 1
- object: finite
- focal_length_mm: 10
- numerical_aperture: 0.0667
- wavelength_um: 0.54607
- reading: AI

## Description

The relay lens of a telescope by Lockheed, built like a microscope objective. It enlarges the first
image about 10.7 times. All lenses are of calcium fluoride and one lanthanum crown glass, and five
wavelengths come to the same focus. The lengths are for a focal length of 10 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at a distance of 7.89 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.0667.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.72 | 0.684 | 1.65426 / 58.15 |  |
| 2 | 5.468 | 2.014 | air |  |
| 3 | 4.522 | 0.855 | 1.435 / 95.06 |  |
| 4 | -11.377 | 0.212 | air |  |
| 5 | 19.364 | 0.684 | 1.65426 / 58.15 |  |
| 6 | 3.054 | 0.252 | air |  |
| 7 | 3.467 | 0.855 | 1.435 / 95.06 |  |
| 8 | -12.162 | 112.6063 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Table III in text.md |
| magnification | magnification, 80 divided by 7.5 |  | -10.67 |  | 0.35 | printed | f-numbers of both images, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not in Table III. It follows from Table I: 0.000359 f in front of surface
  15, whose radius is 0.000306 f there and 0.672 f here. That gives 7.89 mm, with an error of about
  0.05 mm because Table I has only three digits.
- The numerical aperture at the object belongs to the f-number of 7.5 at the first image.
- The table was read by an AI from the text of the patent and traced before it was taken.
