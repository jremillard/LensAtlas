# Endoscope objective of two plastic lenses with a diffractive face, 135 degree field

- lens: US5980454A/fig-3
- source: US5980454A
- example: The objective of FIG. 3 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.689
- half_field_deg: 67.5
- wavelength_um: 0.535
- reading: AI

## Description

A tiny, cheap wide-angle objective for an endoscope with a camera chip. Two molded plastic lenses
stand between glass windows. A diffractive relief on the flat front face corrects the color fringes
at the edge of the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices at 535 nm are not in the patent. They are those of SF11 and acrylic (PMMA) from the
  catalogs.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at 535 nm, first order. A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5, diameter 0.61.
- Aperture: 0.61 mm diameter at the stop.
- Half field: 67.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.762 | 1.79191 | window, SF11 |
| 2 | infinity | 0.05 | air |  |
| 3 | infinity | 1.016 | 1.49363 | acrylic, diffractive |
| 4 | 1.651 | 1.667 | air |  |
| 5 | infinity | 0.254 | air | stop |
| 6 | 1.744 | 1.651 | 1.49363 | acrylic |
| 7 | -1.63748 | 1.016 | air | asphere |
| 8 | infinity | 0.762 | 1.79191 | window, SF11 |
| 9 | infinity | 1.113645 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1.44701 | 1.019928E-02 | 6.27469E-02 |

Diffractive terms, in mm of light path at 0.535 µm:

| surface | C2 | C4 |
|---|---|---|
| 3 | 0.014817 | -0.00019152 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| phase | added light path of the diffractive face | at r = 2 mm, 535 nm | 0.056 | mm | 0.001 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance between the front window and the first lens is not printed; 0.05 mm is a guess. It
  does not change the focal length.
- The sign of the diffractive terms: with + (the path grows with the height, a weak negative lens)
  the picture height is the same for 486, 535 and 588 nm within 0.1 percent; with - it would change
  by 1 to 2 percent. The purpose of the relief is to correct this error, so + is right.
- Surface 7 is printed as a formula: -0.610694 r²/(1 + sqrt(1 + 0.166711 r²)) + 0.01019928 r⁴ +
  0.0627469 r⁶. Radius and K are worked out from it.
- The last window belongs to the camera chip. The patent does not print where the image lies; the
  paraxial focus is 1.11 mm behind the window.
- The patent prints no focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
