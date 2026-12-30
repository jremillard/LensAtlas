# Collimator lens for fiber optics, 1 element, 1.6 mm

- lens: US5204781A/example-1
- source: US5204781A
- example: Example 1 in text.md
- type: single lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.6
- wavelength_um: 1.3
- reading: AI

## Description

A single lens with two aspheric surfaces by Hoya Corporation. It turns the light of a laser diode
into a parallel beam or focuses it into an optical fiber. The focal length is 1.6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the laser, 1300 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.6. The patent prints no value; the lens is sharp up to about this
  one.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.56629 | 1.7 | 1.782999 | element 1, asphere |
| 2 | -3.27588 | 0.8373811 | air | to the image, asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.45998 | -4.89857E-02 | -2.4842E-02 |
| 2 | -19.612476 | -7.47572E-02 | 1.56673E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6 | mm | 0.0064 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a working distance of 0.84 mm. The paraxial focus of the table lies at 0.8374
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
