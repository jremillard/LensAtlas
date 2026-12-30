# Collimator for an optical disc head, 2 cemented elements, 16.9 mm

- lens: US6418108B1/example-1
- source: US6418108B1
- example: Example 1, table 1 in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The collimator of an optical head by Sony for discs with a thin cover layer. The light starts at the
face of a small grating plate, passes a beam splitter and leaves the cemented pair nearly parallel.
The pair is moved along the axis to correct the spherical aberration that a cover layer of the wrong
thickness makes. Its focal length is 16.93 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 8.
- Aperture: 4.7 mm diameter at the stop.
- Field: not given.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.8 | 1.5168 / 64.17 | diffraction grating plate |
| 2 | infinity | 10.13 | air |  |
| 3 | infinity | 2.2 | 1.5168 / 64.17 | polarizing beam splitter |
| 4 | infinity | 1.734906 | air |  |
| 5 | 22.032 | 1.63 | 1.78472 / 25.76 | element 1 |
| 6 | 8.213 | 2.1 | 1.58267 / 46.47 | element 2 |
| 7 | -11.74 | 3.265094 | air |  |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | distance of the front focus from surface 1, where the light starts |  | 0 | mm | 0.3 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture on the side of the light source is printed as 0.14. The diameter at the
  stop is calculated from it.
- The patent sets the light source on surface 1 (distance 0). With the printed indices (d line) the
  light is exactly parallel for a source 0.25 mm in front of it.
- The head works at 635 nm. The table prints the index at the d line and the Abbe number.
- The objective behind it (numerical aperture 0.85) is not printed. The patent prints 0.1891 for the
  magnification of both together.
- The table was read by an AI from the text of the patent and traced before it was taken.
