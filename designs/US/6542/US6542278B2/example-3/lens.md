# Laser scanning lens, 2 elements, 189.3 mm

- lens: US6542278B2/example-3
- source: US6542278B2
- example: Numerical Example 3, Table 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 189.3
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index and Abbe number are at the d line (587.6 nm). The laser has another wavelength.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: r'(Y) = r (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with r the printed radius. It is measured in the plane parallel to the axis.

## System

- Object at infinity.
- Stop: 30 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -88.4696, x: 125.792 | 11 | 1.5306/55.5 | asphere |
| 2 | toroid | y: -46.3992, x: -23.2332 | 75 | air | asphere |
| 3 | toroid | y: -392.336, x: infinity | 8 | 1.5306/55.5 | asphere |
| 4 | toroid | y: -1299.61, x: -51.6075 | 109.3 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.53919 | 1.16E-06 | 1.3454E-09 | -1.0869E-12 | 1.8381E-16 |
| 2 | -0.84605 | 3.1227E-07 | 5.2023E-10 | 5.337E-13 | -3.911E-16 |
| 3 | -60.16 | 2.1181E-07 | -2.0371E-11 | 1.1352E-15 | -2.8961E-20 |
| 4 | 14.945 | 2.0402E-08 | -3.1687E-12 | 2.5003E-16 | -8.3205E-21 |

Change of the radius across the scan line on the side + of y:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | 2.3894E-04 | -3.3019E-08 | 3.7861E-11 | 3.0235E-15 | 1.2754E-18 |
| 4 | 4.3841E-05 | -9.5098E-09 | 2.2922E-12 | -2.5033E-16 | 9.8322E-21 |

Change of the radius across the scan line on the side - of y:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | 1.6111E-04 | 4.3136E-08 | -4.7776E-12 | -1.9275E-16 | 3.0513E-18 |
| 4 | 1.7411E-05 | 3.4739E-09 | -1.0058E-12 | 1.2191E-16 | -5.2795E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) | at 780 nm, the wavelength of the laser | 189.3 | mm | 3 | printed | phi_mf = 5.2818E-03 in Table 4, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- With 1.5306, the index of the d line, the focal length is 186.7 mm. At 780 nm this plastic has
  about 1.5242: then it is 189.3 mm, as printed, and the focus lies at 109.26 mm, on the drum.
- Check over the scan up to 33 degrees with the index 1.5242: along the scan line the focus stays
  within 1.2 mm of the drum, and the spot moves evenly to 0.1 %. Across it the magnification from
  the mirror to the drum stays between 2.73 and 2.85, which is what this patent is about; the focus
  lies 4 mm behind the drum in the middle and 15 to 24 mm at the ends if the line focus stands
  exactly on the turning point of the light.
- The patent names the two sides s and e. Which one is + is not printed in the table; it is chosen
  here.
- D4e is printed "D43e".
- The table was read by an AI from the text of the patent and traced before it was taken.
