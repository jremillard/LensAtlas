# Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.4 to 2.49

- lens: US10955731B2/example-2
- source: US10955731B2
- example: Example 2, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.1
- f_number: 2.4 to 2.49
- half_field_deg: 68.5 to 66.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 6 aspheric surfaces. The
focal length is 1 to 1.1 mm at f/2.4 to 2.49, with a half field of 68.5 to 66.6 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 36.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d28 | d30 | d41 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.4 | 68.5 | 2.8812 | 2.1201 | 0.3994 | 151 |
| 2 | 1.1 | 2.49 | 66.6 | 1.6538 | 2.4791 | 1.2678 | 151 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.9079 | 1.0788 | 1.53158 / 55.08 | asphere |
| 2 | -25.4736 | 0.589 | air | asphere |
| 3 | 9.7505 | 0.3596 | 1.7725 / 49.60 |  |
| 4 | 4.7786 | 1.0706 | air |  |
| 5 | 7.3025 | 0.2597 | 1.84666 / 23.78 |  |
| 6 | 3.7145 | 1.0392 | air |  |
| 7 | 7.0365 | 0.2199 | 1.713 / 53.94 |  |
| 8 | 2.9665 | 2.9612 | air |  |
| 9 | -4.1804 | 1.0989 | 1.48749 / 70.44 |  |
| 10 | -17.9678 | 0.166 | air |  |
| 11 | -8.7274 | 1.4976 | 1.51742 / 52.43 |  |
| 12 | -5.7455 | 0.6047 | air |  |
| 13 | 14.6763 | 0.9824 | 1.8061 / 33.27 |  |
| 14 | -61.1918 | 2.1942 | air |  |
| 15 | infinity | 0.5491 | 1.7495 / 35.28 |  |
| 16 | -12.7883 | 8.0145 | air |  |
| 17 | 9.5882 | 2.5766 | 1.497 / 81.54 |  |
| 18 | -5.825 | 0.2817 | 1.84666 / 23.78 |  |
| 19 | -13.8999 | 0.0198 | air |  |
| 20 | infinity | 0.2797 | 1.84666 / 23.78 |  |
| 21 | 5.9495 | 3.1498 | 1.497 / 81.54 |  |
| 22 | -8.4749 | 0.2428 | air |  |
| 23 | -4.904 | 0.6793 | 1.51007 / 56.24 | asphere |
| 24 | -4.3065 | 5.7618 | air | asphere |
| 25 | 10.7729 | 1.5956 | 1.80518 / 25.46 |  |
| 26 | 46.2731 | 16.8001 | air |  |
| 27 | -7.9915 | 0.6993 | 1.51007 / 56.24 | asphere |
| 28 | -8.6678 | d28 | air | asphere |
| 29 | 8.2588 | 1.6388 | 1.7725 / 49.60 |  |
| 30 | infinity | d30 | air |  |
| 31 | 34.0741 | 0.1998 | 1.84666 / 23.78 |  |
| 32 | 4.3536 | 0.9561 | 1.5168 / 64.20 |  |
| 33 | -33.8351 | 0.0801 | air |  |
| 34 | 16.2834 | 0.5492 | 1.80518 / 25.46 |  |
| 35 | -34.9191 | 1.4025 | air |  |
| 36 | infinity | 2.7898 | air | stop |
| 37 | -3.2753 | 0.1998 | 1.7725 / 49.60 |  |
| 38 | 5.3721 | 1.5291 | 1.497 / 81.54 |  |
| 39 | -5.3721 | 0.0821 | air |  |
| 40 | 25.631 | 1.7951 | 1.497 / 81.54 |  |
| 41 | -4.3429 | d41 | air |  |
| 42 | 26.1649 | 0.718 | 1.84666 / 23.78 |  |
| 43 | -26.1649 | 2.5419 | air |  |
| 44 | infinity | 5.2045 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.720476226 | 5.75006814E-02 | -1.72972594E-02 | 7.97691844E-04 | 1.57132058E-03 | -5.18503593E-04 | 1.93557046E-05 | 2.25310382E-05 | -4.27161375E-06 | -2.08528647E-07 | 1.42969725E-07 | -8.81157296E-09 | -1.96414701E-09 | 2.70277271E-10 | 7.39423462E-12 | -2.88172434E-12 | 7.49579344E-14 | 1.11036186E-14 | -5.78506271E-16 |
| 2 | -1.344494389 | 6.78906885E-02 | -2.93415712E-02 | 5.38981746E-03 | 4.32516564E-04 | -1.15006799E-04 | -1.17066206E-04 | 3.91433642E-05 | -8.72372255E-08 | -1.75904815E-06 | 1.97563675E-07 | 3.47096985E-08 | -7.02160093E-09 | -2.92194522E-10 | 1.14703851E-10 | -2.38412308E-13 | -8.85553448E-13 | 1.10267166E-14 | 2.68472348E-15 |
| 23 | -4.15411613 | 0 | 2.86429932E-03 | -1.15050329E-03 | 1.13239238E-03 | -1.04674457E-03 | 4.76743637E-04 | 2.5687583E-05 | -1.12253925E-04 | 2.37814097E-05 | 1.0828541E-05 | -4.26448341E-06 | -3.40367212E-07 | 3.0840229E-07 | -1.17538677E-08 | -1.01818415E-08 | 9.62485431E-10 | 1.27111026E-10 | -1.61726141E-11 |
| 24 | -2.17118171 | 0 | 3.45041376E-03 | 1.6898875E-03 | -1.71836545E-03 | 2.00209337E-04 | 4.80310331E-04 | -2.10850001E-04 | -3.68072935E-05 | 3.4220322E-05 | 1.46962438E-07 | -3.01850339E-06 | 2.13772689E-07 | 1.55548465E-07 | -1.80810226E-08 | -4.25599033E-09 | 6.21337245E-10 | 4.71035459E-11 | -7.848179E-12 |
| 27 | -1 | 0 | -2.8923996E-04 | 1.48490918E-04 | -1.06705449E-05 | -3.61122708E-05 | 6.76550318E-06 | 1.17949562E-06 | -3.08590935E-07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 28 | -1 | 0 | -1.40539423E-04 | 9.6070701E-05 | 4.34184025E-06 | -2.69340928E-05 | 4.33647796E-06 | 9.18024094E-07 | -2.05676424E-07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 1 | mm | 0.004 | printed | Table 5 |
| f_2 | focal length (absolute value) | position 2 | 1.1 | mm | 0.0044 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- Printed with a fault: "2.7027727 IE" is read as 2.70277271.
- Two flat mirrors fold the light. They are left out here and the path is drawn straight: the
  thickness of surface 16 is the sum 4.1328 + 3.8817, that of surface 26 the sum 10.4459 + 6.3542.
- The table was read by an AI from the text of the patent and traced before it was taken.
