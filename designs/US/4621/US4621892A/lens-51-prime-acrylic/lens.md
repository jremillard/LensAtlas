# Scanning lens on a turning disc, 65 mm, f/125

- lens: US4621892A/lens-51-prime-acrylic
- source: US4621892A
- example: Lenses 51' and 52' of acrylic, text paragraph 71, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 65
- f_number: 125
- half_field_deg: 10
- wavelength_um: 0.633
- reading: AI

## Description

A single acrylic lens with one aspheric surface for a bar code reader. Many such lenses sit on a
turning disc. Each one passes through the fixed laser beam, so the lens itself moves sideways and
swings the spot over the bar code; there is no turning mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 71.5 from surface 1.
- Stop: surface 1.
- F-number 125 (focal length divided by entrance pupil diameter).
- Half field: 10 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.2522 | 10.699 | 1.4885 |  |
| 2 | -48.8494 | 481.7124 | air | asphere |

Materials are given by their refractive index.

| surface | K | A2 | A4 |
|---|---|---|---|
| 2 | 0 | 2.4669E-03 | 2.7914E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65 | mm | 0.26 | printed | data of the lens, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints for the second surface a radius and the coefficients "A2" and "B2": the sag is
  taken as the sphere plus A2 r² + B2 r⁴. The term A2 changes the curvature on the axis; only with
  it is the focal length the printed one. Here they are A2 and A4 of surface 2.
- The picture is 10 times as large as the scan of the lens (m = 10): the laser light starts from a
  point about 71.5 mm in front of the lens, which is the focal length times 1.1, and comes together
  about 11 focal lengths behind it. The object distance here is that value, not a printed one.
- The scan is a sideways movement of the lens, not a field angle: the half field of 10 degrees is
  the angle at which the light leaves.
- The table was read by an AI from the text of the patent and traced before it was taken.
