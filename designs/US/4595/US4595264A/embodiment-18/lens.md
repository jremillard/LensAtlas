# Optical disc lens, two lenses with one asphere, NA 0.47

- lens: US4595264A/embodiment-18
- source: US4595264A
- example: Embodiment 18, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- numerical_aperture: 0.47
- wavelength_um: 0.8
- reading: AI

## Description

A lens that focuses a laser on an optical disc through its cover, by Olympus. It has only two single
lenses of glass, and one surface (the back of the second lens) is aspheric. All lengths are for a
focal length of 1; the text says that the real lens has 4.6 mm. From the patent "Lens system for
optical recording type disks".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 800 nm, the wavelength of the laser. Abbe numbers are not printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.94.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9754 | 0.3806 | 1.51032 |  |
| 2 | 6.2192 | 0.2676 | air |  |
| 3 | 0.4665 | 0.128 | 1.51032 |  |
| 4 | 1.2122 | 0.4564 | air | asphere |
| 5 | infinity | 0.2609 | 1.48821 | cover of the disc |

Materials are the index only.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 4.752E-01 | 5.427E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table |
| cover_image | distance of the picture behind the front of the disc cover |  | 0.2609 | mm | 0.013 | printed | text: thickness of the cover glass |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1 mm.
- The cover glass of the disc is given once for all embodiments, in the text behind the last one.
- The formula of the asphere is an image in the text. With E as the r^4 term and F as the r^6 term
  all rays meet at the back of the cover.
- The picture lies 0.012 mm behind the back of the cover, in all other embodiments within 0.001 mm.
  The working distance may be a misprint (0.4644 would fit). It is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
