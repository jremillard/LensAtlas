# US6654183B2, table II: two aspheric lenses that make a laser beam evenly bright, Galilean form

- lens: US6654183B2/table-2
- source: US6654183B2
- example: Table II, in text.md
- type: laser beam shaper
- elements: 2
- surfaces: sphere, cubic spline
- materials: fused silica, one index
- configurations: 1
- object: infinity
- wavelength_um: 0.532
- reading: AI

## Description

Two lenses by IBM that change the brightness across a laser beam without loss. The beam comes in
with the usual bell shape, bright in the middle, and leaves evenly bright over a disk of 3.25 mm
radius with a soft edge, still parallel. The first aspheric surface spreads the middle of the
beam, the second one makes all rays parallel again. No rays cross between the lenses, unlike in
the other form of the same patent family (US6295168B1, table I). The patent gives both surfaces as
tables of the sag, without a formula.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- The index at 532 nm, the wavelength of the patent: SiO2 1.460706.
- Cubic spline: a surface that is round about the axis. Its sag at the distance rho from the axis,
  between rho(i-1) and rho(i) with h = rho(i) - rho(i-1), is M(i-1) (rho(i) - rho)³ / (6h) + M(i)
  (rho - rho(i-1))³ / (6h) + (sag(i-1) - M(i-1) h²/6) (rho(i) - rho) / h + (sag(i) - M(i) h²/6)
  (rho - rho(i-1)) / h. M is the second derivative of the sag. The surface ends at the last rho.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 7.6.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | SiO2 | thickness not given, see the notes |
| 2 | cubic spline | 75.5977172 | 150 | air | asphere 1, radius at the center only |
| 3 | cubic spline | 132.0534655 | 5 | SiO2 | asphere 2, radius at the center only |
| 4 | sphere | infinity |  | air |  |

SiO2 is fused silica with the index 1.460706.

| spline | surface 2 | surface 3 |
|---|---|---|
| rho(0) | 0.00 | 0.00 |
| rho(1) | 0.05 | 0.05 |
| rho(2) | 0.10 | 0.10 |
| rho(3) | 0.15 | 0.15 |
| rho(4) | 0.20 | 0.20 |
| rho(5) | 0.25 | 0.25 |
| rho(6) | 0.30 | 0.30 |
| rho(7) | 0.35 | 0.35 |
| rho(8) | 0.40 | 0.40 |
| rho(9) | 0.45 | 0.45 |
| rho(10) | 0.50 | 0.50 |
| rho(11) | 0.55 | 0.55 |
| rho(12) | 0.60 | 0.60 |
| rho(13) | 0.65 | 0.65 |
| rho(14) | 0.70 | 0.70 |
| rho(15) | 0.75 | 0.75 |
| rho(16) | 0.80 | 0.80 |
| rho(17) | 0.85 | 0.85 |
| rho(18) | 0.90 | 0.90 |
| rho(19) | 0.95 | 0.95 |
| rho(20) | 1.00 | 1.00 |
| rho(21) | 1.05 | 1.05 |
| rho(22) | 1.10 | 1.10 |
| rho(23) | 1.15 | 1.15 |
| rho(24) | 1.20 | 1.20 |
| rho(25) | 1.25 | 1.25 |
| rho(26) | 1.30 | 1.30 |
| rho(27) | 1.35 | 1.35 |
| rho(28) | 1.40 | 1.40 |
| rho(29) | 1.45 | 1.45 |
| rho(30) | 1.50 | 1.50 |
| rho(31) | 1.55 | 1.55 |
| rho(32) | 1.60 | 1.60 |
| rho(33) | 1.65 | 1.65 |
| rho(34) | 1.70 | 1.70 |
| rho(35) | 1.75 | 1.75 |
| rho(36) | 1.80 | 1.80 |
| rho(37) | 1.85 | 1.85 |
| rho(38) | 1.90 | 1.90 |
| rho(39) | 1.95 | 1.95 |
| rho(40) | 2.00 | 2.00 |
| rho(41) | 2.05 | 2.05 |
| rho(42) | 2.10 | 2.10 |
| rho(43) | 2.15 | 2.15 |
| rho(44) | 2.20 | 2.20 |
| rho(45) | 2.25 | 2.25 |
| rho(46) | 2.30 | 2.30 |
| rho(47) | 2.35 | 2.35 |
| rho(48) | 2.40 | 2.40 |
| rho(49) | 2.45 | 2.45 |
| rho(50) | 2.50 | 2.50 |
| rho(51) | 2.55 | 2.55 |
| rho(52) | 2.60 | 2.60 |
| rho(53) | 2.65 | 2.65 |
| rho(54) | 2.70 | 2.70 |
| rho(55) | 2.75 | 2.75 |
| rho(56) | 2.80 | 2.80 |
| rho(57) | 2.85 | 2.85 |
| rho(58) | 2.90 | 2.90 |
| rho(59) | 2.95 | 2.95 |
| rho(60) | 3.00 | 3.00 |
| rho(61) | 3.05 | 3.05 |
| rho(62) | 3.10 | 3.10 |
| rho(63) | 3.15 | 3.15 |
| rho(64) | 3.20 | 3.20 |
| rho(65) | 3.25 | 3.25 |
| rho(66) | 3.30 | 3.30 |
| rho(67) | 3.35 | 3.35 |
| rho(68) | 3.40 | 3.40 |
| rho(69) | 3.45 | 3.45 |
| rho(70) | 3.50 | 3.50 |
| rho(71) | 3.55 | 3.55 |
| rho(72) | 3.60 | 3.60 |
| rho(73) | 3.65 | 3.65 |
| rho(74) | 3.70 | 3.70 |
| rho(75) | 3.75 | 3.75 |
| rho(76) | 3.80 | 3.80 |
| rho(77) | 3.85 | 3.85 |
| rho(78) | 3.90 | 3.90 |
| rho(79) | 3.95 | 3.95 |
| rho(80) | 4.00 | 4.00 |
| rho(81) | 4.05 | 4.05 |
| sag(0) | 0.000000 | 0.000000 |
| sag(1) | 0.000017 | 0.000009 |
| sag(2) | 0.000069 | 0.000035 |
| sag(3) | 0.000155 | 0.000079 |
| sag(4) | 0.000275 | 0.000141 |
| sag(5) | 0.000429 | 0.000221 |
| sag(6) | 0.000617 | 0.000318 |
| sag(7) | 0.000837 | 0.000432 |
| sag(8) | 0.001089 | 0.000564 |
| sag(9) | 0.001373 | 0.000714 |
| sag(10) | 0.001688 | 0.000881 |
| sag(11) | 0.002032 | 0.001065 |
| sag(12) | 0.002406 | 0.001266 |
| sag(13) | 0.002808 | 0.001485 |
| sag(14) | 0.003236 | 0.001721 |
| sag(15) | 0.003691 | 0.001974 |
| sag(16) | 0.004170 | 0.002243 |
| sag(17) | 0.004672 | 0.002530 |
| sag(18) | 0.005197 | 0.002833 |
| sag(19) | 0.005742 | 0.003153 |
| sag(20) | 0.006306 | 0.003489 |
| sag(21) | 0.006888 | 0.003841 |
| sag(22) | 0.007486 | 0.004210 |
| sag(23) | 0.008099 | 0.004594 |
| sag(24) | 0.008726 | 0.004994 |
| sag(25) | 0.009364 | 0.005410 |
| sag(26) | 0.010012 | 0.005841 |
| sag(27) | 0.010669 | 0.006287 |
| sag(28) | 0.011334 | 0.006748 |
| sag(29) | 0.012003 | 0.007223 |
| sag(30) | 0.012677 | 0.007713 |
| sag(31) | 0.013354 | 0.008217 |
| sag(32) | 0.014031 | 0.008735 |
| sag(33) | 0.014709 | 0.009266 |
| sag(34) | 0.015384 | 0.009810 |
| sag(35) | 0.016057 | 0.010367 |
| sag(36) | 0.016726 | 0.010936 |
| sag(37) | 0.017389 | 0.011517 |
| sag(38) | 0.018046 | 0.012109 |
| sag(39) | 0.018695 | 0.012713 |
| sag(40) | 0.019335 | 0.013326 |
| sag(41) | 0.019966 | 0.013950 |
| sag(42) | 0.020587 | 0.014582 |
| sag(43) | 0.021196 | 0.015224 |
| sag(44) | 0.021793 | 0.015873 |
| sag(45) | 0.022377 | 0.016529 |
| sag(46) | 0.022948 | 0.017191 |
| sag(47) | 0.023506 | 0.017858 |
| sag(48) | 0.024048 | 0.018530 |
| sag(49) | 0.024576 | 0.019205 |
| sag(50) | 0.025089 | 0.019882 |
| sag(51) | 0.025586 | 0.020560 |
| sag(52) | 0.026066 | 0.021237 |
| sag(53) | 0.026531 | 0.021911 |
| sag(54) | 0.026979 | 0.022583 |
| sag(55) | 0.027411 | 0.023248 |
| sag(56) | 0.027825 | 0.023906 |
| sag(57) | 0.028223 | 0.024554 |
| sag(58) | 0.028604 | 0.025191 |
| sag(59) | 0.028967 | 0.025814 |
| sag(60) | 0.029313 | 0.026420 |
| sag(61) | 0.029642 | 0.027008 |
| sag(62) | 0.029954 | 0.027574 |
| sag(63) | 0.030249 | 0.028117 |
| sag(64) | 0.030527 | 0.028634 |
| sag(65) | 0.030787 | 0.029123 |
| sag(66) | 0.031031 | 0.029583 |
| sag(67) | 0.031258 | 0.030012 |
| sag(68) | 0.031468 | 0.030410 |
| sag(69) | 0.031662 | 0.030775 |
| sag(70) | 0.031839 | 0.031107 |
| sag(71) | 0.032000 | 0.031406 |
| sag(72) | 0.032145 | 0.031674 |
| sag(73) | 0.032274 | 0.031909 |
| sag(74) | 0.032387 | 0.032114 |
| sag(75) | 0.032485 | 0.032288 |
| sag(76) | 0.032567 | 0.032433 |
| sag(77) | 0.032634 | 0.032550 |
| sag(78) | 0.032687 | 0.032639 |
| sag(79) | 0.032724 | 0.032703 |
| sag(80) | 0.032747 | 0.032741 |
| sag(81) | 0.032756 | 0.032756 |
| M(0) | 0.0132279 | 0.0075727 |
| M(1) | 0.0143442 | 0.0064546 |
| M(2) | 0.0133954 | 0.0074088 |
| M(3) | 0.0136743 | 0.0071101 |
| M(4) | 0.0135075 | 0.0073510 |
| M(5) | 0.0138956 | 0.0066861 |
| M(6) | 0.0125100 | 0.0067046 |
| M(7) | 0.0128644 | 0.0072954 |
| M(8) | 0.0128326 | 0.0073137 |
| M(9) | 0.0126054 | 0.0066497 |
| M(10) | 0.0111459 | 0.0068876 |
| M(11) | 0.0124111 | 0.0065997 |
| M(12) | 0.0112098 | 0.0075134 |
| M(13) | 0.0099496 | 0.0065468 |
| M(14) | 0.0113919 | 0.0070993 |
| M(15) | 0.0092828 | 0.0058559 |
| M(16) | 0.0090769 | 0.0078770 |
| M(17) | 0.0096094 | 0.0058361 |
| M(18) | 0.0076853 | 0.0071785 |
| M(19) | 0.0076493 | 0.0062498 |
| M(20) | 0.0073174 | 0.0062225 |
| M(21) | 0.0062811 | 0.0072604 |
| M(22) | 0.0059584 | 0.0055359 |
| M(23) | 0.0058854 | 0.0065961 |
| M(24) | 0.0040999 | 0.0064798 |
| M(25) | 0.0041151 | 0.0058845 |
| M(26) | 0.0034397 | 0.0059820 |
| M(27) | 0.0037259 | 0.0061876 |
| M(28) | 0.0008566 | 0.0052677 |
| M(29) | 0.0024477 | 0.0063417 |
| M(30) | 0.0013524 | 0.0053656 |
| M(31) | -0.0006574 | 0.0057958 |
| M(32) | 0.0012773 | 0.0050512 |
| M(33) | -0.0020518 | 0.0051994 |
| M(34) | -0.0002701 | 0.0053511 |
| M(35) | -0.0016677 | 0.0045962 |
| M(36) | -0.0026590 | 0.0050640 |
| M(37) | -0.0020964 | 0.0039476 |
| M(38) | -0.0033555 | 0.0055456 |
| M(39) | -0.0036818 | 0.0026702 |
| M(40) | -0.0035175 | 0.0053738 |
| M(41) | -0.0038484 | 0.0022347 |
| M(42) | -0.0050889 | 0.0048875 |
| M(43) | -0.0045961 | 0.0022152 |
| M(44) | -0.0053267 | 0.0030515 |
| M(45) | -0.0052970 | 0.0023787 |
| M(46) | -0.0046851 | 0.0018338 |
| M(47) | -0.0071624 | 0.0022863 |
| M(48) | -0.0050652 | 0.0010210 |
| M(49) | -0.0061769 | 0.0008296 |
| M(50) | -0.0062271 | 0.0004605 |
| M(51) | -0.0073146 | -0.0002715 |
| M(52) | -0.0053143 | -0.0017743 |
| M(53) | -0.0074281 | 0.0001687 |
| M(54) | -0.0057735 | -0.0037007 |
| M(55) | -0.0078781 | -0.0021660 |
| M(56) | -0.0059142 | -0.0044354 |
| M(57) | -0.0068649 | -0.0040925 |
| M(58) | -0.0074260 | -0.0055945 |
| M(59) | -0.0066311 | -0.0071295 |
| M(60) | -0.0068494 | -0.0066874 |
| M(61) | -0.0067711 | -0.0093210 |
| M(62) | -0.0068660 | -0.0088286 |
| M(63) | -0.0065648 | -0.0105647 |
| M(64) | -0.0076749 | -0.0113125 |
| M(65) | -0.0059356 | -0.0113852 |
| M(66) | -0.0069828 | -0.0127467 |
| M(67) | -0.0069331 | -0.0120280 |
| M(68) | -0.0060846 | -0.0135411 |
| M(69) | -0.0071285 | -0.0130074 |
| M(70) | -0.0062014 | -0.0136293 |
| M(71) | -0.0064660 | -0.0116755 |
| M(72) | -0.0063347 | -0.0140689 |
| M(73) | -0.0065952 | -0.0112491 |
| M(74) | -0.0056846 | -0.0129348 |
| M(75) | -0.0066666 | -0.0114116 |
| M(76) | -0.0060491 | -0.0110189 |
| M(77) | -0.0051368 | -0.0117128 |
| M(78) | -0.0070035 | -0.0093299 |
| M(79) | -0.0052491 | -0.0109675 |
| M(80) | -0.0056000 | -0.0092000 |
| M(81) | -0.0059509 | -0.0074325 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| slope | angle of the light behind the last surface | rays parallel to the axis, height 0 to 3.8 at surface 1 | 0 | rad | 0.0001 | printed | text: the output beam is collimated |

## Printed but not compared

- The curves of the brightness and of the lens distance for other wavelengths. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints rho and the sag. M is calculated here: the cubic spline through all points
  with no slope at the axis.
- The table was read by an AI from the text of the patent and traced. Light that enters parallel
  at the heights 0.2 to 3.8 leaves parallel within 0.01 mrad, and all its paths are equal within
  0.001 wavelengths. Light at 1.0 leaves at 1.792 on the same side of the axis.
- The table goes to 4.05 mm, the printed radius of the clear opening.
- The patent designs for a bell-shaped (Gaussian) beam with w = 2.366 mm and an output of the
  Fermi-Dirac form with R0 = 3.25 mm and W = 0.2 mm.
- The two outer surfaces are plane, as the patent prefers. The thickness of the lenses is not
  printed, and 5 is taken. It changes nothing, since the light is parallel there.
- Table I of this patent is the lens of US6295168B1. Tables IIIA and IIIB (a rectangular beam) add
  one sag for x and one for y; there is no form for such a surface in LensAtlas yet.
