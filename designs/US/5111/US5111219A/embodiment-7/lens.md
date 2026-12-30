# Laser scanning lens, 1 element, half field 56 degrees

- lens: US5111219A/embodiment-7
- source: US5111219A
- example: Embodiment 7, Tables 13 and 14, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 200.99035
- half_field_deg: 56
- wavelength_um: 0.78
- reading: AI

## Description

A compact f-theta lens for a laser printer, by Canon, made of a single lens with two strongly
aspheric surfaces. Toric surfaces give it a different power across the scan line: there it images
the mirror facet onto the drum, so that a tilted facet does no harm. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: rs(y) = rs (1 + D2 y² + D4 y⁴ + D6 y⁶ + D8 y⁸ +
  D10 y¹⁰), with y along the scan line. The patent calls the coefficients A' to E'. It is measured
  in the plane that contains the normal of the curve along the scan line. The radius cell has rs,
  the value on the axis. The formula is a picture in the text of the patent; this one gives its
  printed focus errors across the scan line.

## System

- Object at a distance of -304.42808 from surface 1.
- Stop: 15.05054 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 56 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 8.94552, x: 25.0783 | 5 | 1.57467 | asphere |
| 2 | toroid | y: 7.71858, x: -11.552 | 86.9352 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.63139 | -9.78039E-07 | -3.09809E-09 | 1.79254E-12 | -4.3266E-16 |
| 2 | -7.68973 | -4.97108E-06 | 2.37858E-09 | -1.17732E-12 | -4.13303E-17 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | 0.0159426 | -7.46233e-05 | 1.45733e-07 | 3.30509e-11 | -7.56819e-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 200.99035 | mm | 0.804 | printed | data of Embodiment 7, Tables 13 and 14, in text.md |
| h_14deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 14 deg | 26.96683 | mm | 0.05 | printed | Table 14, text.md |
| h_28deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 28 deg | 54.01959 | mm | 0.05 | printed | Table 14, text.md |
| h_42deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 42 deg | 80.99798 | mm | 0.05 | printed | Table 14, text.md |
| h_56deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 56 deg | 108.00401 | mm | 0.05 | printed | Table 14, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- C2: the patent prints 2.73858E-9. With 2.37858E-9 the printed ray table comes out.
- Across the scan line the focus is off at 42 and 56 degrees, so one of the last terms of the change
  of the radius is probably misprinted. The right number was not found; the printed ones are kept.
- Focus across the scan line at 0, 14, 28, 42, 56 degrees: the patent prints -0.01, 0.04, 0.08,
  1.98, -0.13 mm, the lens here has -0.01, 0.04, 0.14, 3.24, 28.59 mm.
- The light on the turning mirror runs together towards a point 319.479 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 56 degrees: along the scan line the focus stays within 0.1 mm of the drum. Across
  it the magnification from the mirror to the drum is between 3.57 and 5.07, and the focus lies
  between -0.0 and +28.6 mm from the drum if the line focus stands exactly on the turning point of
  the light.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -5.07: the
  image lies 86.9 mm behind the lens, the drum 86.9 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
