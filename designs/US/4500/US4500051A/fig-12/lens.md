# Laser seeker optics with a plastic lens, 27.5 mm

- lens: US4500051A/fig-12
- source: US4500051A
- example: Example of Fig. 12, given in words in text.md
- type: laser seeker
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.5
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: AI

## Description

The light collector in the nose of a guided shell, from the patent "Gyro stabilized optics with
fixed detector". A plastic lens on a gyro gathers the laser light that a target sends back onto a
detector with four quadrants; the spot is blurred on purpose so that all quadrants get light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is the one printed; the wavelength is not told.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 3. No expected value depends on it.
- Aperture: not given in the text. Use an entrance pupil of 24 mm for drawings.
- Half field: 12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.195 | 5.08 | 1.586 | dome of polycarbonate, outer face |
| 2 | 31.115 | 5.08 | air |  |
| 3 | infinity | 5.969 | 1.586 | lens of polycarbonate; this face carries the narrow filter |
| 4 | -14.41704 | 6.096 | air | asphere |
| 5 | 13.97 | 2.286 | 1.586 | window of the detector |
| 6 | 11.684 | 11.684 | air |  |

The index 1.586 is printed for the polycarbonate Lexan 500 and also for the fused silica of the
window, which really has about 1.45.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 8.730239901425E-06 | 5.08031466179E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| blur | diameter of the spot on the detector on the axis | entrance pupil 24 mm | 1.52 | mm | 0.4 | printed | text, "about a 4 degree spot (0.060 diameter)" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this lens in words and in inches; the numbers are converted to mm, the aspheric
  terms with them (printed A4 = 0.143063 and A6 = 5.37105 for inches).
- All faces but those of the lens are spheres around the center of the detector, so their radii are
  also their distances from it. The thicknesses follow from that.
- The focal length is not printed; 27.5 mm follows from the table.
- With both aspheric terms positive all rays within an aperture of 24 mm meet the detector within a
  circle of 1.2 mm; printed is about 1.5 mm. With any other choice of signs the rays at the edge
  miss it by several mm.
- The claims print 0.47 instead of 0.46 inches for the inner radius of the window; that changes
  nothing visible.
- The table was read by an AI from the text of the patent and traced before it was taken.
